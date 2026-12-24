# agent_service (Lec-48)

The Lec-47 MCP-powered agent, served over HTTP with FastAPI so that any program can talk to it.

- `POST /chat` with `{"session_id": "...", "message": "..."}` and the header `Authorization: Bearer <AGENT_API_TOKEN>`
- `POST /chat/stream`: the same request, but one line of JSON for every step of the agent
- `GET /health` for Render's health check

| Variable | Needed? | Meaning |
|---|---|---|
| `GROQ_API_KEY` | yes | your Groq key |
| `AGENT_API_TOKEN` | yes | the token that clients must send; without it the service does not start |
| `TOKEN_BUDGET` | no | tokens the service may use until it restarts, default 30000 |
| `MODEL` | no | default `openai/gpt-oss-120b` |
| `MAX_STEPS` | no | rounds of the agent loop for one question, default 6 |
| `LLM_BASE_URL` | no | default is Groq; another OpenAI-compatible URL also works |

Run locally: copy `.env.example` to `.env`, fill it in, run `uv run main.py`, then open http://127.0.0.1:8000/docs

Deploy on Render: Build Command `uv sync --frozen && uv cache prune --ci`, Start Command `uv run main.py`,
the two required environment variables, health check path `/health`.
