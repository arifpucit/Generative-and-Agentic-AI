# main.py: the MCP agent of Lec-47 as a web service (Lec-48)
import json
import os
from contextlib import asynccontextmanager

import uvicorn
from dotenv import load_dotenv
from fastapi import Depends
from fastapi import FastAPI
from fastapi import Header
from fastapi import HTTPException
from fastapi.responses import StreamingResponse
from fastapi.security import HTTPBearer
from fastmcp import Client
from openai import AsyncOpenAI
from pydantic import BaseModel
from pydantic import Field

# On your laptop the keys can come from a local .env file. On Render they come from
# the service's Environment Variables (a missing .env file is simply ignored).
load_dotenv()


# ================================================================
# Settings: each one can be changed with an environment variable, without touching the code
# ================================================================
MODEL = os.getenv("MODEL", "openai/gpt-oss-120b")
LLM_BASE_URL = os.getenv("LLM_BASE_URL", "https://api.groq.com/openai/v1")   # where the model answers
MAX_STEPS = int(os.getenv("MAX_STEPS", 6))               # limit 1: rounds of the loop for one question
TOKEN_BUDGET = int(os.getenv("TOKEN_BUDGET", 30000))     # limit 2: tokens this service may use until it restarts

# The token that clients must send. A forgotten variable must stop the service, not open it to everyone.
AGENT_API_TOKEN = os.getenv("AGENT_API_TOKEN", "")
if AGENT_API_TOKEN == "":
    raise RuntimeError("Set AGENT_API_TOKEN before you start the service")

SYSTEM_PROMPT = """You are a helpful travel assistant. Use the tools whenever they help to answer the user's question,
then answer briefly."""

# AsyncOpenAI: while one request waits for Groq, the service can work on other requests
llm = AsyncOpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url=LLM_BASE_URL,
    timeout=60,                                          # give up on one call after 60 seconds
    max_retries=5,                                       # wait and try again, for example after Groq's 429 (rate limit)
)


# ================================================================
# Part 1. The tools live on two remote MCP servers (Example 1)
# ================================================================
MCP_SERVERS = {
    "mcpServers": {
        "demo":    {"url": "https://mcp-render-server-xzbh.onrender.com/mcp"},
        "booking": {"url": "https://booking-mcp-server.onrender.com/mcp"},
    }
}
mcp_client = Client(MCP_SERVERS, timeout=120)

# Least privilege: of all the tools that the two servers offer, the agent gets only these three
ALLOWED_TOOLS = ["demo_get_weather", "demo_get_datetime", "booking_search_hotels"]


def mcp_tools_to_schemas(mcp_tools):
    """Convert a list of MCP tools into TOOL_SCHEMAS, the format that the LLM expects."""
    schemas = []
    for tool in mcp_tools:
        schema = {
            "type": "function",
            "function": {
                "name": tool.name,                        # the same name
                "description": tool.description,          # the text that tells the model when to use the tool
                "parameters": tool.input_schema,          # the names and types of the arguments
            },
        }
        schemas.append(schema)
    return schemas


# ================================================================
# Part 2. Run one tool call (Lec-47, plus the check of ALLOWED_TOOLS)
# ================================================================
async def run_tool(tool_call):
    """Send one tool call to the MCP server, and return its result (or an error) as text."""
    name = tool_call.function.name
    print(f"  tool: {name}({tool_call.function.arguments})", flush=True)   # flush=True: show it in the log at once
    if name not in ALLOWED_TOOLS:                         # NEW: the model can write any name, so check it in code
        return "Error: this tool is not available."
    try:                                                  # whatever fails below must not stop the agent
        args = json.loads(tool_call.function.arguments)   # JSON text -> dictionary
        result = await mcp_client.call_tool(
            name,
            args,
            raise_on_error=False,                         # a failing tool gives its error back as a result
        )
    except Exception as error:
        return f"Error: {error}"                          # the model reads this text and can try again

    texts = []
    for block in result.content:                          # an MCP result is a list of content blocks
        if block.type == "text":                          # the model reads text, so skip images and other kinds
            texts.append(block.text)
    if not texts:
        return "(no output)"
    return "\n".join(texts)


# ================================================================
# Part 3. The agent loop (Lec-47, plus `await`, the step limit and the token counter)
# ================================================================
tokens_used = 0                                           # all tokens since the service started


async def call_model(messages):
    """Call the model once, and add the tokens of this call to the counter of the service."""
    global tokens_used
    response = await llm.chat.completions.create(         # NEW: `await`, so other requests can run in the meantime
        model=MODEL,
        messages=messages,
        tools=TOOL_SCHEMAS,
    )
    tokens_used = tokens_used + response.usage.total_tokens
    return response


async def run_agent(messages):
    """Call the model, run the tools it asks for, and repeat, at most MAX_STEPS times."""
    tool_calls = []                                       # what the agent did: we send it back to the client
    tokens = 0                                            # the tokens of this one question
    for step in range(MAX_STEPS):                         # NEW: in Lec-47 this was `while True`
        response = await call_model(messages)
        tokens = tokens + response.usage.total_tokens
        message = response.choices[0].message
        messages.append(message)

        if not message.tool_calls:                        # no tool calls: the model has finished
            return message.content, tool_calls, tokens

        for tool_call in message.tool_calls:              # gpt-oss on Groq asks for one tool per reply; other models may ask for several (parallel tool calls)
            result = await run_tool(tool_call)
            tool_calls.append(f"{tool_call.function.name}({tool_call.function.arguments})")
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result,
            })
    return f"Sorry, I stopped after {MAX_STEPS} steps without a final answer.", tool_calls, tokens


# ================================================================
# Part 4. The web service: it replaces the `input()` chat loop of Lec-47
# ================================================================
sessions = {}                                             # session_id -> the messages of that user (in memory: lost on restart)


@asynccontextmanager
async def lifespan(app):
    """Runs once: connect to the MCP servers when the service starts, disconnect when it stops."""
    global TOOL_SCHEMAS                                   # call_model() reads this variable
    async with mcp_client:
        all_tools = await mcp_client.list_tools()
        tools = []
        for tool in all_tools:
            if tool.name in ALLOWED_TOOLS:                # keep only the tools on our list
                tools.append(tool)
        TOOL_SCHEMAS = mcp_tools_to_schemas(tools)
        print(f"Agent ready with {len(tools)} of the {len(all_tools)} tools on the MCP servers", flush=True)
        yield                                             # the service answers requests while we wait here


app = FastAPI(
    title="Travel Agent",
    lifespan=lifespan,
    dependencies=[Depends(HTTPBearer(auto_error=False))], # only gives the page /docs an "Authorize" button for the token
)


class ChatRequest(BaseModel):
    """The JSON body that a client must send. FastAPI checks it for us."""
    session_id: str
    message: str = Field(max_length=2000)                 # refuse very long messages


def check_access(authorization):
    """Refuse the request before it costs anything: wrong token, or no budget left."""
    if authorization != f"Bearer {AGENT_API_TOKEN}":
        raise HTTPException(status_code=401, detail="Missing or wrong token")
    if tokens_used >= TOKEN_BUDGET:
        raise HTTPException(status_code=429, detail="The token budget of this service is used up")


def load_messages(request):
    """Return the conversation of this session, with the new message at the end."""
    if request.session_id in sessions:
        messages = list(sessions[request.session_id])     # list(): work on a copy, so a failed question changes nothing
    else:
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]   # a new session starts with the system prompt
    messages.append({"role": "user", "content": request.message})
    return messages


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "model": MODEL,
        "tools": len(TOOL_SCHEMAS),
        "sessions": len(sessions),
        "tokens_used": tokens_used,
    }


@app.post("/chat")
async def chat(request: ChatRequest, authorization: str = Header(default="", include_in_schema=False)):
    # Step 1: only clients that know the token may spend our Groq quota, and only until the budget is used up
    check_access(authorization)

    # Step 2: the conversation of this session so far, plus the new message
    messages = load_messages(request)

    # Step 3: run the agent. If Groq fails, write the reason to our log, and send the client a short, fixed sentence
    print(f"[{request.session_id}] {request.message}", flush=True)
    try:
        reply, tool_calls, tokens = await run_agent(messages)
    except Exception as error:
        print(f"  ERROR: {type(error).__name__}: {error}", flush=True)
        raise HTTPException(status_code=503, detail="The agent failed. The reason is in the log of the service.")

    # Step 4: remember the conversation (only when the agent succeeded), and answer in JSON
    sessions[request.session_id] = messages
    return {
        "session_id": request.session_id,
        "reply": reply,
        "tool_calls": tool_calls,
        "tokens": tokens,
    }


# ================================================================
# Part 5 (optional). The same agent, but it reports every step while it works (Example 12)
# ================================================================
def event_line(kind, text):
    """One event = one line of JSON."""
    return json.dumps({"type": kind, "text": text}) + "\n"


async def stream_agent(session_id, messages):
    """The loop of run_agent(). It hands out one event for each tool call, and one for the reply."""
    try:
        for step in range(MAX_STEPS):
            response = await call_model(messages)
            message = response.choices[0].message
            messages.append(message)

            if not message.tool_calls:
                sessions[session_id] = messages
                yield event_line("reply", message.content)    # yield: send this line now, then continue below
                return

            for tool_call in message.tool_calls:
                yield event_line("tool", f"{tool_call.function.name}({tool_call.function.arguments})")
                result = await run_tool(tool_call)
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result,
                })
        sessions[session_id] = messages
        yield event_line("reply", f"Sorry, I stopped after {MAX_STEPS} steps without a final answer.")
    except Exception as error:                            # the status 200 is already sent, so the error is an event too
        print(f"  ERROR: {type(error).__name__}: {error}", flush=True)
        yield event_line("error", "The agent failed. The reason is in the log of the service.")


@app.post("/chat/stream")
async def chat_stream(request: ChatRequest, authorization: str = Header(default="", include_in_schema=False)):
    check_access(authorization)
    messages = load_messages(request)
    print(f"[{request.session_id}] {request.message}", flush=True)
    return StreamingResponse(
        stream_agent(request.session_id, messages),
        media_type="application/x-ndjson",                # "newline-delimited JSON": one JSON object per line
    )


if __name__ == "__main__":
    # Render tells the service which port to use, in the variable PORT. On your laptop it is 8000.
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 8000)))
