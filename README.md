<a id="readme-top"></a>

<h1 align="center">Generative and Agentic AI with Arif Butt</h1>

<p align="center">
  <b>From your first API call to a language model, to AI agents that you build, secure, deploy and connect.</b><br/>
  A hands-on course in 56 Jupyter notebooks by <a href="#meet-your-instructor">Dr. Muhammad Arif Butt</a>,<br/>
  Department of Data Science, University of the Punjab, Lahore.
</p>

<p align="center">
  <b>New here? Start with the <a href="https://arifpucit.github.io/agentic-ai-roadmap/">Course Roadmap</a>:</b><br/>
  one page that shows the whole course, the 4 stages and 11 parts, what every notebook teaches,<br/>
  the skills of each stage, the programming assignments and project ideas.
</p>

<div align="center">

[![Roadmap](https://img.shields.io/badge/Course%20Roadmap-open%20the%20page-brightgreen.svg)](https://arifpucit.github.io/agentic-ai-roadmap/)
[![Course](https://img.shields.io/badge/Course-GenAI%20%26%20Agentic%20AI-blue.svg)](https://arifbutt.me/courses)
[![Notebooks](https://img.shields.io/badge/Notebooks-56-informational.svg)](#lecture-catalog)
[![Local models](https://img.shields.io/badge/Local%20open--weight%20models-40%2B-orange.svg)](#open-weight-models-that-run-on-your-machine)
[![Python](https://img.shields.io/badge/Python-3.12-yellow.svg)](https://www.python.org/downloads/)
[![Package Manager](https://img.shields.io/badge/env-uv-purple.svg)](https://github.com/astral-sh/uv)
[![License](https://img.shields.io/badge/License-Educational-green.svg)](#license)

</div>

<p align="center">
  <a href="#course-roadmap">Roadmap</a> &nbsp;·&nbsp;
  <a href="#how-to-get-the-most-out-of-this-course">How to Study</a> &nbsp;·&nbsp;
  <a href="#lecture-catalog">Lecture Catalog</a> &nbsp;·&nbsp;
  <a href="#programming-assignments">Assignments</a> &nbsp;·&nbsp;
  <a href="#models-in-the-cloud-and-on-your-machine">Models</a> &nbsp;·&nbsp;
  <a href="#quick-start">Quick Start</a> &nbsp;·&nbsp;
  <a href="#api-keys-accounts-and-setup">API Keys</a> &nbsp;·&nbsp;
  <a href="#troubleshooting">Troubleshooting</a>
</p>

## About the Course

This is the companion repository of the **Generative and Agentic AI** course by Dr. Muhammad Arif Butt (Department of Data Science, University of the Punjab). Its **56 hands-on Jupyter notebooks** (Lec_00 to Lec_54, plus Lec_11A) take you from your first API call to a large language model, through the internals of Transformers, fine-tuning and Retrieval-Augmented Generation, all the way to building, securing, deploying and connecting AI agents with MCP, skills, sub-agents, the A2A protocol and agent frameworks.

Every notebook is self-contained, runs top to bottom, and uses **free tiers wherever possible** (Groq, Hugging Face, Google AI Studio, OpenRouter). Along the way you also download **more than 40 open-weight models** and run them on your own computer, with no API key and no cost per call.

<table align="center">
<tr>
<td align="center"><b>56</b><br/>notebooks</td>
<td align="center"><b>11 parts</b><br/>in 4 stages</td>
<td align="center"><b>4</b><br/>programming<br/>assignments</td>
<td align="center"><b>40+</b><br/>open-weight models<br/>on your machine</td>
<td align="center"><b>~1,300</b><br/>interview questions<br/>with answers</td>
<td align="center"><b>7</b><br/>API keys,<br/>5 of them free</td>
</tr>
</table>

### What you will be able to do

By the end of the course you can:

- **Use any model.** Call frontier and open-weight models through their APIs, run open-weight models on your own machine, and write prompts that work and that resist attacks.
- **Work across modalities.** Classify, detect, caption and generate images, transcribe and synthesise speech, and build and deploy apps around these models.
- **Explain what happens inside.** Follow a prompt through tokenization, embeddings and the Transformer to the next token, and fine-tune a model with LoRA and QLoRA.
- **Ground a model in your own data.** Build a RAG application with LangChain and a vector database, and evaluate its retrieval and its answers.
- **Build agents that act safely.** Give a model tools and a ReAct loop, then protect it with permissions, guardrails, hooks and sandboxes.
- **Connect and scale agents.** Use and build MCP servers, extend agents with skills and sub-agents, connect them with the A2A protocol, and build them with LangChain, Deep Agents and the OpenAI Agents SDK.

### Course facts

<table>
<tr><td><b>Level</b></td><td>Undergraduate and graduate</td></tr>
<tr><td><b>Models in the cloud</b></td><td>OpenAI, Anthropic and Google (frontier models); Groq, OpenRouter and Hugging Face (open-weight models)</td></tr>
<tr><td><b>Tools</b></td><td>Python 3.12, <code>uv</code>, Jupyter Lab, Hugging Face, Ollama, Gradio, LangChain, ChromaDB, MCP, Docker</td></tr>
<tr><td><b>Cost</b></td><td>Most of the course runs on free tiers. The lectures that use OpenAI or Anthropic models need pre-paid credit: about US$5 for each provider is enough for the whole course</td></tr>
<tr><td><b>Programming assignments</b></td><td>Four, one at the end of each stage: a multimodal assistant, a fine-tuned model, a voice-enabled RAG assistant and an AI coding agent (see <a href="#programming-assignments">Programming Assignments</a>)</td></tr>
<tr><td><b>Lecture slides</b></td><td><a href="https://arifbutt.me/courses">arifbutt.me/courses</a></td></tr>
<tr><td><b>Video lectures</b></td><td><a href="https://youtube.com/learnwitharif">Learn with Arif on YouTube</a></td></tr>
</table>

## Table of Contents

| The course | Setting up | Reference | About |
|:--|:--|:--|:--|
| [About the Course](#about-the-course)<br/>[Course Roadmap](#course-roadmap)<br/>[How to Get the Most out of this Course](#how-to-get-the-most-out-of-this-course)<br/>[Lecture Catalog](#lecture-catalog)<br/>[Programming Assignments](#programming-assignments)<br/>[Models: in the Cloud and on Your Machine](#models-in-the-cloud-and-on-your-machine) | [Repository Structure](#repository-structure)<br/>[Prerequisites](#prerequisites)<br/>[Quick Start](#quick-start)<br/>[Detailed Setup](#detailed-setup)<br/>[API Keys](#api-keys-accounts-and-setup)<br/>[Optional Tools](#optional-tools-for-specific-lectures)<br/>[Google Colab](#running-the-notebooks-on-google-colab) | [Free Tiers and Rate Limits](#free-tiers-rate-limits-and-shared-servers)<br/>[Daily Workflow](#daily-workflow)<br/>[Troubleshooting](#troubleshooting) | [Contributing](#contributing)<br/>[Meet Your Instructor](#meet-your-instructor)<br/>[License](#license) |

## Course Roadmap

The course has **eleven parts** in **four stages**. Each stage builds on the one before it: first you *use* AI models, then you *understand and adapt* them, then you *connect them to your own data*, and finally you *let them act* as agents. Stages 1 to 3 are the **Generative AI** half of the course, and stage 4 is the **Agentic AI** half. Every stage ends with a [programming assignment](#programming-assignments): a complete project that you build yourself with what the stage taught.

<p align="center"><img src="images/readme-fig-01.png" width="100%" alt="The course roadmap: 56 notebooks in 11 parts and 4 stages, each stage ending with a programming assignment"></p>

Click a part number to jump to its lectures in the [Lecture Catalog](#lecture-catalog). The same roadmap is also a web page that you can click through, the **[Generative and Agentic AI Roadmap](https://arifpucit.github.io/agentic-ai-roadmap/)**: it has a page for every stage and every part, and a search over all the topics of the course.

| Stage | Part | Lectures | Theme | Highlights |
|:--|:--:|:--|:--|:--|
| 1&nbsp;·&nbsp;Use | [0](#part-0-and-1-set-up-frontier-models-and-prompting) | Lec_00 | **Lab set-up** | `uv`, the course environment, hardware and library health checks |
| 1&nbsp;·&nbsp;Use | [1](#part-0-and-1-set-up-frontier-models-and-prompting) | Lec_01 – Lec_04 | **Frontier models and prompting** | OpenAI, Anthropic and Google SDKs; prompt and context engineering; prompt injection |
| 1&nbsp;·&nbsp;Use | [2](#part-2-open-source-models-and-llm-apps) | Lec_05 – Lec_12, Lec_11A | **Open-source models and LLM apps** | Colab and Kaggle, Hugging Face Hub, Groq/HF/OpenRouter routers, Ollama, Gradio, HF Spaces, conversational agents, coding agents, `transformers.pipeline()` |
| 1&nbsp;·&nbsp;Use | [3](#part-3-multi-modality-and-evaluation) | Lec_13 – Lec_15 | **Multi-modality and evaluation** | computer vision from CNNs to vision-language models; audio, speech and video; metrics, benchmarks and leaderboards |
| 2&nbsp;·&nbsp;Understand | [4](#part-4-under-the-hood) | Lec_16 – Lec_21 | **Under the hood** | tokenization, embeddings, neural network recap, the Transformer architecture, self-attention, KV cache, MoE, `AutoModel` |
| 2&nbsp;·&nbsp;Understand | [5](#part-5-fine-tuning) | Lec_22 – Lec_26 | **Fine-tuning** | LoRA, quantization, QLoRA; fine-tuning TinyLlama with PEFT, TRL and Unsloth |
| 3&nbsp;·&nbsp;Connect | [6](#part-6-databases) | Lec_27 – Lec_29 | **Databases** | SQL, NoSQL and vector databases: MySQL, SQLite, MongoDB, ChromaDB |
| 3&nbsp;·&nbsp;Connect | [7](#part-7-langchain-and-retrieval-augmented-generation) | Lec_30 – Lec_38 | **LangChain and RAG** | models, prompts, memory, chains, loaders, splitters, vector stores, retrievers; building and evaluating RAG apps |
| 4&nbsp;·&nbsp;Act | [8](#part-8-ai-agents-and-agent-safety) | Lec_39 – Lec_43 | **AI agents and their safety** | from LLM apps to agents, tool calling, ReAct; permissions, guardrails, hooks; sandboxing with containers and microVMs |
| 4&nbsp;·&nbsp;Act | [9](#part-9-model-context-protocol-mcp) | Lec_44 – Lec_48 | **Model Context Protocol (MCP)** | MCP in Claude Desktop, MCP concepts, building and deploying MCP servers, MCP clients in Python, deploying an agent as a web service |
| 4&nbsp;·&nbsp;Act | [10](#part-10-skills-multi-agent-systems-and-agent-frameworks) | Lec_49 – Lec_54 | **Skills, multi-agent systems and frameworks** | agent skills, sub-agents and the A2A protocol; LangChain agents, Deep Agents and the OpenAI Agents SDK |

<p align="right"><a href="#readme-top">↑ Back to top</a></p>

## How to Get the Most out of this Course

### How every notebook is built

All the notebooks follow one pattern, so you always know where you are:

1. **Learning agenda.** The numbered list of sections at the top. Read it first: it is the plan of the lecture.
2. **Concepts.** Short explanations with figures, one numbered section per idea.
3. **Hands-on examples.** Code cells that you run in order. Most outputs are saved in the notebook, so you can also read a lecture on GitHub before you run anything.
4. **Interview questions.** 48 of the 56 notebooks end with questions on that lecture, about 1,300 in all. Each answer stays hidden until you click its question.

### A routine for every lecture

| When | What to do |
|:--|:--|
| **Before the lecture** | Update your copy (`git pull`, then `uv sync`). Read the notebook's agenda. Get the keys and tools that the lecture needs: the **Keys** column of the [Lecture Catalog](#lecture-catalog) and the table below tell you which. |
| **During the lecture** | Follow in your own copy of the notebook, and run each cell when I run it. |
| **After the lecture** | Run the whole notebook from top to bottom on your own machine. Then change one thing in every example (the prompt, the model, a parameter), predict what will happen, and run it. |
| **Before the next lecture** | Answer the interview questions without opening the answers. Open only the ones you could not answer. |
| **At the end of a stage** | Do its [programming assignment](#programming-assignments): one complete project, built in four or five steps, that uses the lectures of the whole stage. |

### Habits that pay off

- **Type, do not paste.** The notebooks are provided to save you typing, but I strongly recommend that you type the programs yourself, change the code and experiment with it, and do some "scuba diving" into the underlying concepts. *"The best way to learn programming is by programming!"*
- **Work in a copy.** Before you change a notebook, duplicate it inside `Notebooks/` under a new name, for example `Lec_07_mine.ipynb`. Paths such as `../keys`, `../data` and `../images` keep working, and `git pull` never collides with your edits (see [Daily Workflow](#daily-workflow)).
- **Run the cells in order.** Later cells use what earlier cells created. When a notebook behaves strangely, restart the kernel and run it again from the top.
- **Expect different words.** A language model does not give the same answer twice, so your output will differ from the saved one. Compare the idea, not the wording.
- **Start with the free keys, and spend quota with care.** Free tiers have per-minute and per-day limits: do not put model calls in a loop (see [Free Tiers, Rate Limits and Shared Servers](#free-tiers-rate-limits-and-shared-servers)).
- **Keep your keys out of the notebooks.** They live in `keys/.env` and nowhere else.

### Plan ahead: what each part needs

Sign up for keys and install software a few days before the part that needs them. The keys are explained in [API Keys](#api-keys-accounts-and-setup), the software in [Optional Tools](#optional-tools-for-specific-lectures).

| Part | API keys | Software and accounts |
|:--|:--|:--|
| 0–1 | OpenAI, Anthropic, Google | `git` and `uv` (see [Quick Start](#quick-start)) |
| 2 | Groq, HF, OpenRouter, OpenAI, Anthropic | Google and Kaggle accounts (Lec_05), Ollama, GitHub and Render accounts (Lec_10), a coding agent (Lec_11A) |
| 3 | OpenAI, Anthropic, Groq, Google | ffmpeg (Lec_14); about 12 GB of free disk for the models of Lec_13, and again for Lec_14 |
| 4 | OpenAI (Lec_17) | NLTK data (Lec_16); the Llama 3.2 licence accepted on Hugging Face (Lec_21) |
| 5 | HF | Google Colab with a free T4 GPU, Ollama |
| 6 | OpenAI (Lec_29) | MySQL (Lec_27), MongoDB (Lec_28) |
| 7 | Groq, OpenRouter, Google | Ollama (Lec_30) |
| 8 | Groq, OpenAI, OpenRouter, Weather | A Playwright browser (Lec_40), Docker and `sbx` (Lec_43) |
| 9 | Groq, Weather, OpenAI, Anthropic, HF | Claude Desktop, Node.js, GitHub and Render accounts |
| 10 | Groq, OpenAI, HF, Weather | Claude Desktop (Lec_49), Docker (Lec_53) |

<p align="right"><a href="#readme-top">↑ Back to top</a></p>

## Lecture Catalog

All notebooks live in [`Notebooks/`](Notebooks). The **Keys** column lists the API keys a notebook reads from `keys/.env` (see [API Keys](#api-keys-accounts-and-setup)); a dash means none. ² Lec_05 reads its key from the Colab or Kaggle secrets panel, not from `keys/.env`. A [programming assignment](#programming-assignments) follows the last part of each stage.

### Part 0 and 1: Set-up, Frontier Models and Prompting

| Lec | Notebook | What you learn | Keys |
|:--:|:--|:--|:--|
| 00 | [Setting up Lab Environment](Notebooks/Lec_00_%28Setting_up_Lab_Environment%29.ipynb) | Jupyter recap, installing the tools, building the course environment with `uv`, hardware check, a 109-package health check | – |
| 01 | [Hello to OpenAI Text-Based Models](Notebooks/Lec_01_%28Hello_to_OpenAI_Text_Based_Models%29.ipynb) | The OpenAI SDK and the `Responses` API, its arguments, hands-on examples | OpenAI |
| 02 | [Hello to Anthropic Text-Based Models](Notebooks/Lec_02_%28Hello_to_Anthropic_Text_Based_Models%29.ipynb) | The Anthropic SDK and the Claude family of models | Anthropic |
| 03 | [Hello to Google Text-Based Models](Notebooks/Lec_03_%28Hello_to_Google_Text_Based_Models%29.ipynb) | The Google Gen AI SDK and the Gemini family of models | Google |
| 04 | [Prompt Engineering and Injection Attacks](Notebooks/Lec_04_%28Prompt_Engineering_Injection_Attacks%29.ipynb) | Prompt and context engineering, prompt templates, zero/one/few-shot, reasoning models, CoT and ToT, anti-hallucination techniques, prompt injection, validating input and output with Pydantic | OpenAI |

### Part 2: Open-Source Models and LLM Apps

| Lec | Notebook | What you learn | Keys |
|:--:|:--|:--|:--|
| 05 | [A Hello to Google Colab and Kaggle](Notebooks/Lec_05_%28A_Hello_to_Google_Colab%29.ipynb) | Platforms for running ML/DL code, Google Colab and Kaggle notebooks, secrets on each, free and paid compute compared | OpenAI ² |
| 06 | [A Walk-Through of the Hugging Face Hub](Notebooks/Lec_06_%28A_Walk_Through_of_Hugging_Face_Hub%29.ipynb) | The Hugging Face ecosystem: models, datasets, Spaces and Buckets | HF |
| 07 | [Accessing OS LLMs via Groq, HF and OpenAI-Compatible APIs](Notebooks/Lec_07_%28Accessing_OS_LLMs_via_Groq_HF_OpenAI_Inference_API%29.ipynb) | The Hugging Face router, Groq and OpenRouter, with native SDKs and the OpenAI Chat Completions and Responses APIs | Groq, HF, OpenRouter |
| 08 | [Accessing OS LLMs using Ollama](Notebooks/Lec_08_%28Accessing_OS_LLMs_using_Ollama%29.ipynb) | Local LLM runtimes, Ollama GUI/CLI/API, agent harnesses on Ollama, GGUF and llama.cpp, vLLM and AirLLM, building your own inference server | – |
| 09 | [Developing LLM Apps using Gradio](Notebooks/Lec_09_%28Developing_LLM_Apps_using_Gradio%29.ipynb) | Gradio components and seven LLM apps on Ollama, Groq and Claude models: Q/A bots on files, papers, YouTube transcripts and web pages | Groq, Anthropic |
| 10 | [Deploying LLM Apps on HF Spaces](Notebooks/Lec_10_%28Deploying_LLM_Apps_on_HF_Spaces%29.ipynb) | Hugging Face Spaces from the web UI and from Python (free accounts host static Spaces), deploying a Gradio app on Render, AI-based security apps (traffic, malware and phishing classifiers) | Groq, HF |
| 11 | [Designing Conversational AI Agents](Notebooks/Lec_11_%28Designing_Conversational_AI_Agents%29.ipynb) | Stateless vs. stateful chatbots with the Chat Completions and Responses APIs (OpenAI and Ollama models), short- and long-term memory, the AI recommendation poisoning attack | OpenAI |
| 11A | [Coding Agents](Notebooks/Lec_11A_%28Coding_Agents%29.ipynb) | Agentic coding assistants, Claude Code, slash commands, context management, `CLAUDE.md`, the `.claude/` directory, spec-driven development | – |
| 12 | [Accessing OS LLMs using HF Transformers Pipeline](Notebooks/Lec_12_%28Accessing_OS_LLMs_using_HF_Transformers_Pipeline%29.ipynb) | `transformers.pipeline()` for NLP tasks, chat templates, the five ways to download and run an open-weight model | – |

### Part 3: Multi-Modality and Evaluation

| Lec | Notebook | What you learn | Keys |
|:--:|:--|:--|:--|
| 13 | [Multi-Modality of AI Models I](Notebooks/Lec_13_%28Multi_Modality_of_AI_Models_I%29.ipynb) | Computer vision through its history: pixels and filters, CNN classification, YOLO detection and segmentation, faces, OCR, ViT, CLIP and SigLIP 2, captioning, cloud and local vision-language models, image generation | OpenAI, Anthropic |
| 14 | [Multi-Modality of AI Models II](Notebooks/Lec_14_%28Multi_Modality_of_AI_Models_II%29.ipynb) | Audio AI: spectrograms, sound classification, voice activity detection, wav2vec2, CLAP, Whisper, audio LLMs, text-to-speech and voice cloning, a voice-assistant project, video understanding and generation | Groq, Google, OpenAI |
| 15 | [From ML Metrics to LLM Evaluation](Notebooks/Lec_15_%28From_ML_Metrics_to_LLM_Evaluation_Benchmarks_and_Leaderboards%29.ipynb) | Choosing a model, scaling laws, classical metrics, why LLM evaluation differs, evaluation tiers, benchmarks and leaderboards | OpenAI |

> **Programming Assignment 1** comes here, at the end of stage 1: [Multimodal AI Assistant](https://drive.google.com/file/d/1JTZuilOv_tKGzj3nEQ6WDqpP3l9qkEqw/view?usp=sharing). You build one assistant in five versions, as a team on GitHub: chat, memory, voice, vision and drawing. See [Programming Assignments](#programming-assignments).

### Part 4: Under the Hood

| Lec | Notebook | What you learn | Keys |
|:--:|:--|:--|:--|
| 16 | [Hands-on Tokenization](Notebooks/Lec_16_%28Hands_on_Understanding_of_Tokenization%29.ipynb) | Classical and LLM tokenizers, Hugging Face tokenizers for base and chat models | – |
| 17 | [Hands-on Vectorization](Notebooks/Lec_17_%28Hands_on_Understanding_of_Vectorization%29.ipynb) | Frequency- and prediction-based vectorization, SentenceTransformers and OpenAI embeddings, t-SNE | OpenAI |
| 18 | [Recap of Deep Neural Networks](Notebooks/Lec_18_%28Recap_of_Deep_Neural_Networks%29.ipynb) | Deep learning architectures, gradient descent, MLPs, how LLMs are pre-trained | – |
| 19 | [A Deep Dive into Transformers I](Notebooks/Lec_19_%28A_Deep_Dive_into_Transformer_Architecture-I%29.ipynb) | Encoder and decoder stacks, GPT vs. BERT, decoder-only models, positional encoding | – |
| 20 | [A Deep Dive into Transformers II](Notebooks/Lec_20_%28A_Deep_Dive_into_Transformer_Architecture-II%29.ipynb) | Self-attention step by step; masked, cross and multi-head attention; layer normalization, the LM head, KV cache, Mixture of Experts | – |
| 21 | [Load and Run OS LLMs with AutoModel](Notebooks/Lec_21_%28Load_and_Run_OS_LLMs_using_AutoModel_and_AutoTokenizer%29.ipynb) | Inside a downloaded model; inference with `pipeline()`, `generate()` and a manual forward pass | – |

### Part 5: Fine-Tuning

| Lec | Notebook | What you learn | Keys |
|:--:|:--|:--|:--|
| 22 | [Fine-Tuning LLMs I](Notebooks/Lec_22_%28Fine_Tuning_LLMs_I%29.ipynb) | Pre-training vs. fine-tuning, fine-tuning strategies, a deep dive into LoRA | – |
| 23 | [Fine-Tuning LLMs II](Notebooks/Lec_23_%28Fine_Tuning_LLMs_II%29.ipynb) | Quantization (INT8, INT4, NF4), QLoRA, paged optimizers, memory comparisons | – |
| 24 | [Fine-Tuning with PEFT](Notebooks/Lec_24_%28FineTuning_PEFT%29.ipynb) | Fine-tuning TinyLlama with LoRA adapters using PEFT | HF |
| 25 | [Fine-Tuning with TRL](Notebooks/Lec_25_%28FineTuning_TRL%29.ipynb) | Dataset curation, training with TRL, pushing adapters and merged models to the Hub, GGUF for Ollama and llama.cpp | HF |
| 26 | [Fine-Tuning with Unsloth](Notebooks/Lec_26_%28FineTuning_Unsloth%29.ipynb) | The same pipeline, faster and leaner with Unsloth | HF |

> [!NOTE]
> Lec_24 to Lec_26 train a model and need an NVIDIA GPU: use your own machine or a free T4 GPU on Google Colab.

> **Programming Assignment 2** comes here, at the end of stage 2: [Fine-Tuning a Small Language Model](https://drive.google.com/file/d/1eD6IopWmaqb1rVGeVYFbdXNMunvTSK_N/view?usp=sharing). You make your own dataset, fine-tune a small model on it with LoRA or QLoRA on a free Colab GPU, measure what the fine-tuning changed, and publish the model on Hugging Face. See [Programming Assignments](#programming-assignments).

### Part 6: Databases

| Lec | Notebook | What you learn | Keys |
|:--:|:--|:--|:--|
| 27 | [Modern DB Landscape](Notebooks/Lec_27_%28Modern_DB_Landscape%29.ipynb) | SQL, NoSQL and vector databases; hands-on MySQL and SQLite | – |
| 28 | [Hands-on MongoDB](Notebooks/Lec_28_%28Hands_on_MongoDB%29.ipynb) | MongoDB via `mongosh`, Compass, `pymongo` and MongoDB Atlas | – |
| 29 | [Hands-on ChromaDB](Notebooks/Lec_29_%28Hands_on_ChromaDB%29.ipynb) | Vector databases, ChromaDB with custom embeddings, CRUD operations, storage structure, GUI tools | OpenAI |

### Part 7: LangChain and Retrieval-Augmented Generation

| Lec | Notebook | What you learn | Keys |
|:--:|:--|:--|:--|
| 30 | [LangChain and its Models Component](Notebooks/Lec_30_%28Overview_of_LangChain_and_its_Models_Component%29.ipynb) | Why LangChain, closed- and open-source chat models, images in and out, embedding models | Groq, OpenRouter (OpenAI, Anthropic, Google optional) |
| 31 | [LangChain Prompts](Notebooks/Lec_31_%28LangChain_Prompts_Components%29.ipynb) | `PromptTemplate` and `ChatPromptTemplate` | Groq |
| 32 | [LangChain Memory](Notebooks/Lec_32_%28LangChain_Memory_Components%29.ipynb) | Short-term memory, trimming history, many users, persistence, long-term memory | Groq |
| 33 | [LangChain Chains](Notebooks/Lec_33_%28LangChain_Chains_Component%29.ipynb) | LCEL chains, output parsers, sequential/parallel/branching chains, robust chains | Groq |
| 34 | [LangChain Document Loaders](Notebooks/Lec_34_%28LangChain_Document_Loaders%29.ipynb) | The `Document` object; loading files, web pages, big files and databases; custom loaders; reading scanned pages and tables with OCR and a vision-language model | Google |
| 35 | [LangChain Text Splitters](Notebooks/Lec_35_%28LangChain_Text_Splitters%29.ipynb) | Chunking by length, text structure, document structure and meaning; LLM-based chunking; choosing a splitter | Groq |
| 36 | [LangChain and Vector DBs](Notebooks/Lec_36_%28LangChain_and_Vector_DBs%29.ipynb) | Vector stores, storing, searching and filtering documents, the indexing pipeline, keyword search with SQLite FTS5, choosing a vector store | Groq |
| 37 | [LangChain Retrievers](Notebooks/Lec_37_%28LangChain_Retrievers%29.ipynb) | Vector-store and other retrievers, query rewriting, re-ranking, keyword and hybrid search | Groq |
| 38 | [Building and Evaluating RAG Apps](Notebooks/Lec_38_%28Building_and_Evaluating_RAG_Apps%29.ipynb) | The complete RAG pipeline, a RAG app over a YouTube lecture built stage by stage, failure modes, evaluating retrieval and generation with an LLM judge, RAGAS and DeepEval | Groq |

> **Programming Assignment 3** comes here, at the end of stage 3: [Voice-Enabled Hybrid RAG Assistant](https://drive.google.com/file/d/1ZA14AxV_I0Hzz5eZBoUOgIucT6p0k0I2/view?usp=sharing). You build a LangChain application that answers questions about your own PDF, Word and Excel files and pictures, by text or by voice, and you measure how good its answers are. See [Programming Assignments](#programming-assignments).

### Part 8: AI Agents and Agent Safety

| Lec | Notebook | What you learn | Keys |
|:--:|:--|:--|:--|
| 39 | [From GenAI Apps to AI Agents](Notebooks/Lec_39_%28From_GenAI_Apps_to_AI_Agents%29.ipynb) | LLM apps, workflow design patterns, an AI agent with the ReAct loop | Groq |
| 40 | [Agentic AI and Tool Calling I](Notebooks/Lec_40_%28Agentic_AI_and_Tool_Calling-I%29.ipynb) | What a tool is, the tool-call workflow, hosted built-in tools of OpenAI, Groq and OpenRouter, computer use and browser automation | Groq, OpenAI, OpenRouter |
| 41 | [Agentic AI and Tool Calling II](Notebooks/Lec_41_%28Agentic_AI_and_Tool_Calling-II%29.ipynb) | Custom function tools step by step, a weather tool, a ReAct agent with native tool calling (Agent = Model + Harness) | Groq, Weather |
| 42 | [Agent Permissions and Guardrails](Notebooks/Lec_42_%28Agent_Permissions_and_Guardrails%29.ipynb) | Dangerous tools with human approval, an attack lab, hardening the harness with guardrails and hooks | Groq, OpenAI |
| 43 | [Sandboxing Agents: Containers and MicroVMs](Notebooks/Lec_43_%28Sandboxing_Agents_Containers_and_MicroVMs%29.ipynb) | What a sandbox is, a vulnerable agent inside a Docker container and inside a microVM sandbox, agentic security threats | Groq |

### Part 9: Model Context Protocol (MCP)

| Lec | Notebook | What you learn | Keys |
|:--:|:--|:--|:--|
| 44 | [Accessing MCP Servers in Claude Desktop](Notebooks/Lec_44_%28Accessing_MCP_Servers_in_Claude_Desktop%29.ipynb) | MCP clients and servers, the Claude ecosystem, remote and local MCP servers in Claude Desktop, Claude Desktop with Ollama-hosted models | – |
| 45 | [Conceptual Understanding of MCP](Notebooks/Lec_45_%28Conceptual_Understanding_of_Model_Context_Protocol%29.ipynb) | Agentic protocols, why MCP, its architecture, transports, primitives, and communication life cycle; what is new in the 2026-07-28 specification | – |
| 46 | [Creating, Deploying and Accessing your own MCP Servers](Notebooks/Lec_46_%28Creating_Deploying_and_Accessing_your_own_MCP_Servers%29.ipynb) | Building an MCP server with FastMCP, the MCP Inspector, deploying on Render, flight- and hotel-search servers | Weather |
| 47 | [Accessing MCP Servers from Python](Notebooks/Lec_47_%28Accessing_Local_and_Remote_MCP_Servers_from_Python%29.ipynb) | Your program as the MCP host: local and remote servers, the low-level `mcp` SDK, an MCP-powered agent, provider-side MCP | Groq, OpenAI, Anthropic, HF, Weather |
| 48 | [Deploy an Agent on Render](Notebooks/Lec_48_%28Deploy_Agent_on_Render_Access_from_Python%29.ipynb) | Turning an agent into a FastAPI web service, testing it locally, deploying it on Render, calling it from Python, production readiness | Groq |

### Part 10: Skills, Multi-Agent Systems and Agent Frameworks

| Lec | Notebook | What you learn | Keys |
|:--:|:--|:--|:--|
| 49 | [Extending AI Agents with Skills](Notebooks/Lec_49_%28Extending_AI_Agents_with_Skills%29.ipynb) | Agent skills and progressive disclosure, writing skills, skills in Claude Desktop, adding skill support to your own agent, skills vs. tools vs. MCP | Groq |
| 50 | [Sub-Agents and Multi-Agent Systems](Notebooks/Lec_50_%28Sub_Agents_and_multi_agent_systems%29.ipynb) | Sub-agents from scratch, orchestrators, parallel sub-agents, handoffs; the **A2A protocol** (v1.0): Agent Cards, Tasks, Messages, Artifacts, an A2A server and client from scratch and with the official `a2a-sdk` | Groq |
| 51 | [Building AI Agents using LangChain I](Notebooks/Lec_51_%28Building_AI_Agents_using_LangChain_Part_I%29.ipynb) | `create_agent()`: models, system prompts, tools, memory, images and audio, MCP servers, runtime context | Groq, OpenAI, Weather, HF |
| 52 | [Building AI Agents using LangChain II](Notebooks/Lec_52_%28Building_AI_Agents_using_LangChain_Part_II%29.ipynb) | Middleware: long conversations, human approval, guardrails, dynamic agents, skills, sub-agents; a coding agent in one `create_agent()` | Groq, Weather |
| 53 | [Building Deep Agents using LangChain](Notebooks/Lec_53_%28Building_Deep_Agents_using_LangChain%29.ipynb) | Deep agents: execution environments, context management, delegation and steering; a capstone attack on a coding agent; serving with `langgraph dev` | OpenAI, Groq, Weather |
| 54 | [Building AI Agents using OpenAI Agents SDK](Notebooks/Lec_54_%28Building_AI_Agents_using_OpenAI_Agents_SDK%29.ipynb) | The OpenAI Agents SDK: agents, tools, memory, MCP, runtime context, human approval, guardrails, skills, agents as tools and handoffs | Groq, OpenAI, HF, Weather |

> **Programming Assignment 4** comes here, at the end of stage 4: [Building an Agent Harness](https://drive.google.com/file/d/1O-orSYGizzioANTCquz04FJxv2tj3dfX/view?usp=sharing). You build your own AI coding agent with guardrails, a sandbox, skills, memory, sub-agents and MCP tools. See [Programming Assignments](#programming-assignments).

<p align="right"><a href="#readme-top">↑ Back to top</a></p>

## Programming Assignments

A lecture teaches one idea at a time; an assignment makes you put the ideas together. The course has **four programming assignments**, one at the end of each stage of the [roadmap](#course-roadmap). In each one you build a complete project of your own **in four or five steps**, and every step builds on the steps before it.

Click a title to open its handout, a PDF on Google Drive. Each handout is short: it says what every step must do, shows examples from the instructor's solution, closes every step with a **Done when** check, and ends with what to submit. The handouts call the assignments Project-1 to Project-4.

| # | Assignment and handout | What you build, step by step | You also need | Do it after |
|:--:|:--|:--|:--|:--|
| 1 | [**Multimodal AI Assistant**](https://drive.google.com/file/d/1JTZuilOv_tKGzj3nEQ6WDqpP3l9qkEqw/view?usp=sharing)<br/>Project-1 · 9 pages<br/>group of 2 or 3 | A personal AI assistant with a web page, written with Gradio or with HTML, CSS, JavaScript and FastAPI. One menu switches it between local models (Ollama) and free cloud models. You build it as a team on GitHub, with branches, pull requests and releases.<br/>**Five versions:** chat → memory → voice → vision and OCR → drawing | Ollama, a free key from Groq, OpenRouter or Google AI Studio, a GitHub account for every member | Stage 1<br/>([Part 3](#part-3-multi-modality-and-evaluation)) |
| 2 | [**Fine-Tuning a Small Language Model**](https://drive.google.com/file/d/1eD6IopWmaqb1rVGeVYFbdXNMunvTSK_N/view?usp=sharing)<br/>Project-2 · 9 pages<br/>individual | A model of under 2 billion parameters that learns one subject it knows nothing about. You make the dataset yourself, fine-tune the model with LoRA or QLoRA, and show with a before-and-after test what the fine-tuning changed.<br/>**Five phases:** dataset → test before → fine-tune → compare before and after → publish on Hugging Face | Google Colab (free T4 GPU) or Kaggle, a Hugging Face account, Ollama | Stage 2<br/>([Part 5](#part-5-fine-tuning)) |
| 3 | [**Voice-Enabled Hybrid RAG Assistant**](https://drive.google.com/file/d/1ZA14AxV_I0Hzz5eZBoUOgIucT6p0k0I2/view?usp=sharing)<br/>Project-3 · 10 pages<br/>individual | A LangChain application that answers questions about your own documents of four kinds (PDF, Word, Excel and pictures) and names the source of every answer. You type or speak, and you read or listen.<br/>**Four versions:** lexical RAG with voice → semantic RAG → hybrid search, reranking and a comparison → evaluation with a golden dataset | Ollama, a microphone; a free Groq or OpenRouter key is optional | Stage 3<br/>([Part 7](#part-7-langchain-and-retrieval-augmented-generation)) |
| 4 | [**Building an Agent Harness**](https://drive.google.com/file/d/1O-orSYGizzioANTCquz04FJxv2tj3dfX/view?usp=sharing)<br/>Project-4 · 22 pages<br/>individual | Your own AI coding agent for the terminal, a small relative of Claude Code, built with LangChain and Deep Agents.<br/>**Five versions:** coding agent → guardrails and a verification gate → deep agent in a Docker sandbox → skills and long-term memory → sub-agents and MCP tools | Ollama, Docker (from Version 3); a free Groq or OpenRouter key is optional | Stage 4<br/>([Part 10](#part-10-skills-multi-agent-systems-and-agent-frameworks)) |

**How the four fit together.** The first three are three ways to give a model knowledge that it was not trained on. The fourth lets the model act.

1. **Project-1 writes the knowledge into the prompt.** It is simple and it works, until the knowledge no longer fits in the context window.
2. **Project-2 trains it into the weights** with LoRA or QLoRA, and measures what that changed.
3. **Project-3 retrieves it** from your documents at the moment a question is asked.
4. **Project-4 gives the model tools and a harness**, so that it plans, edits files, runs tests, and asks you before a risky command.

**How to work on an assignment**

- **Do them in order, each one after its stage.** A handout assumes the lectures of its stage, and the later handouts refer back to the earlier projects.
- **Build one step at a time, and keep the old steps working.** Every step ends with a **Done when** check that tells you when it is finished. Before you release something new, check that everything old still runs.
- **Know what you submit.** AI coding assistants (Lec_11A) are allowed within each handout's rules. Say where you used one, and be ready to explain every part of your work.
- **You can do all four for free.** They run on local models with Ollama and on free tiers: Groq, OpenRouter, Google AI Studio, a Colab GPU and the Hugging Face Hub. All four need a free GitHub account: your repositories are private, with the course instructor as a collaborator, and no key may ever be committed to one.

<p align="right"><a href="#readme-top">↑ Back to top</a></p>

## Models: in the Cloud and on Your Machine

Every model in this course is used in one of two places:

- **In the cloud.** The provider runs the model and you call its API with a key. Frontier models (GPT, Claude, Gemini) are used only this way (Lec_01 to Lec_03). Open-weight models can be called this way too, through Groq, OpenRouter or Hugging Face (Lec_07).
- **On your own machine.** You download an open-weight model's files once and run it yourself: free, private and offline. There are five ways to do it, from "a tool does everything" to "you build the model by hand":

<p align="center"><img src="images/hf-fig-01-readme.png" width="900" alt="Ways to access an open-weights LLM: a cloud provider, then five ways on your own machine"></p>

Lec_08 teaches way 1 (Ollama and llama.cpp), Lec_12 way 2 (`pipeline()`) and an overview of all five, and Lec_21 ways 3 and 4 (Auto classes and the model's own class).

### Open-weight models that run on your machine

The notebooks download more than 40 open-weight models and run them **on your own computer**. The first run downloads a model's files; every later run loads them from your disk, without internet, API key or cost per call. Models that the notebooks only call in the cloud (on Groq, OpenRouter or Hugging Face) are not listed here.

| Family | Models | Download | Lectures |
|:--|:--|--:|:--|
| Text-generation LLMs (🤗 `transformers`) | TinyLlama-1.1B-Chat, Qwen2.5-0.5B-Instruct, Llama-3.2-1B, SmolLM2-135M-Instruct, GPT-2 | 6.5 GB | 08, 12, 20, 21, 23–26 |
| Quantized GGUF models (Ollama, llama.cpp) | `llama3.2:1b`, `llama3.2`, `deepseek-r1:1.5b`, Gemma-3-1B-it, `qwen3.5` | 5.5 GB (12 GB with `qwen3.5`) | 08, 09, 11, 11A, 30, 44 |
| Classic NLP models | RoBERTa (emotions), BERT (NER), DistilBART, OPUS-MT (English → Urdu), DistilBERT (SQuAD), BERT-base, BART-base | 3.7 GB | 12, 21 |
| Embedding and re-ranking models | all-MiniLM-L6-v2, all-mpnet-base-v2, ms-marco-MiniLM-L6-v2 | 620 MB | 17, 29, 30, 35–38 |
| Vision models | ResNet-50, YOLO26, YOLOE, YuNet, SFace, EasyOCR, ViT, CLIP, SigLIP 2, ViT-GPT2, Qwen3.5-0.8B, sd-turbo | 11.4 GB | 13, 14, 30 |
| Audio and video models | AST, Silero VAD, wav2vec2, CLAP, Whisper, Kokoro, MMS-TTS, OmniVoice, text-to-video-ms-1.7b | 10.6 GB | 14 |
| Document-understanding models | Docling (layout and tables), RapidOCR | 562 MB | 34 |
| Fine-tuned models published by the course | A fine-tuned Llama-3.2-1B; TinyLlama as LoRA adapters, merged models and GGUF files | 2.2 to 2.5 GB each | 06, 24–26 |

**Every model in detail.** Click a family to see each model's maker, parameter count, download size, licence and lectures.

<details>
<summary><b>Text-generation LLMs</b>: run with 🤗 <code>transformers</code></summary>

| Model | Maker | Params | Download | What it does in the course | Licence | Lec |
|:--|:--|:--:|--:|:--|:--|:--|
| [TinyLlama-1.1B-Chat](https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0) | TinyLlama | 1.1B | 2.2 GB | Small chat model; AirLLM in Lec_08; the base model that Lec_24–26 fine-tune | Apache-2.0 | 08, 12, 21, 24–26 |
| [Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct) | Alibaba (Qwen) | 0.49B | 988 MB | Small chat model behind your own inference server (Lec_08) and the five ways to load a model (Lec_12) | Apache-2.0 | 08, 12 |
| [Llama-3.2-1B 🔒](https://huggingface.co/meta-llama/Llama-3.2-1B) | Meta | 1.24B | 2.5 GB | Base (not chat) decoder-only model: looking inside a downloaded model | Llama 3.2 Community | 21 |
| [SmolLM2-135M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) | Hugging Face | 135M | 269 MB | Tiny chat model loaded in FP32, BF16, INT8 and INT4 to compare memory | Apache-2.0 | 23 |
| [GPT-2](https://huggingface.co/openai-community/gpt2) | OpenAI | 124M | 548 MB | Text generation with and without the KV cache, timed | MIT | 20 |

</details>

<details>
<summary><b>Quantized GGUF models</b>: run with Ollama or llama.cpp</summary>

| Model | Maker | Params | Download | What it does in the course | Licence | Lec |
|:--|:--|:--:|--:|:--|:--|:--|
| [`llama3.2:1b`](https://ollama.com/library/llama3.2) | Meta | 1.2B | 1.3 GB | The default local model for the Ollama CLI, API and Python demos (Q8_0) | Llama 3.2 Community | 08, 09, 11, 11A |
| [`llama3.2` (3B)](https://ollama.com/library/llama3.2) | Meta | 3.2B | 2.0 GB | A stronger local chat model for apps and LangChain (Q4_K_M) | Llama 3.2 Community | 09, 11, 30 |
| [`deepseek-r1:1.5b`](https://ollama.com/library/deepseek-r1) | DeepSeek | 1.8B | 1.1 GB | A small reasoning model that shows its thinking (an alternative in the apps) | MIT | 09, 11 |
| [Gemma-3-1B-it GGUF (`mygemma`)](https://huggingface.co/unsloth/gemma-3-1b-it-GGUF) | Google | 1.0B | 1.1 GB | A raw GGUF file turned into a custom Ollama model with a Modelfile, then run with llama.cpp (Q8_0) | Gemma Terms of Use | 08 |
| [`qwen3.5` (9B)](https://ollama.com/library/qwen3.5) | Alibaba (Qwen) | 9.0B | 6.5 GB | Claude Desktop on a local model; `qwen3.5:4b` (3.3 GB) suits a laptop better | Apache-2.0 | 44 |

</details>

<details>
<summary><b>Classic NLP models</b>: encoders, encoder-decoders and task models</summary>

| Model | Maker | Params | Download | What it does in the course | Licence | Lec |
|:--|:--|:--:|--:|:--|:--|:--|
| [roberta-base-go_emotions](https://huggingface.co/SamLowe/roberta-base-go_emotions) | SamLowe | 125M | 499 MB | Text classification into 28 emotion labels | MIT | 12 |
| [bert-base-NER](https://huggingface.co/dslim/bert-base-NER) | dslim | 108M | 433 MB | Named-entity recognition (people, places, organisations) | MIT | 12 |
| [distilbart-cnn-12-6](https://huggingface.co/sshleifer/distilbart-cnn-12-6) | Hugging Face | 306M | 1.2 GB | Summarization | Apache-2.0 | 12 |
| [opus-mt-en-ur](https://huggingface.co/Helsinki-NLP/opus-mt-en-ur) | Helsinki-NLP | 76M | 306 MB | English → Urdu translation | Apache-2.0 | 12 |
| [distilbert-base-cased-distilled-squad](https://huggingface.co/distilbert/distilbert-base-cased-distilled-squad) | Hugging Face | 65M | 261 MB | Question answering: finds the answer span in a text | Apache-2.0 | 12 |
| [bert-base-uncased](https://huggingface.co/google-bert/bert-base-uncased) | Google | 110M | 440 MB | An encoder-only model, opened up | Apache-2.0 | 21 |
| [bart-base](https://huggingface.co/facebook/bart-base) | Meta | 139M | 558 MB | An encoder-decoder model, opened up | Apache-2.0 | 21 |

</details>

<details>
<summary><b>Embedding and re-ranking models</b>: the engines of search and RAG</summary>

| Model | Maker | Params | Download | What it does in the course | Licence | Lec |
|:--|:--|:--:|--:|:--|:--|:--|
| [all-MiniLM-L6-v2](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) | sentence-transformers | 23M | 91 MB | Turns a text into 384 numbers; also ChromaDB's default embedding model | Apache-2.0 | 17, 29, 30, 35–38 |
| [all-mpnet-base-v2](https://huggingface.co/sentence-transformers/all-mpnet-base-v2) | sentence-transformers | 109M | 438 MB | A larger embedding model: 768 numbers per text | Apache-2.0 | 29 |
| [ms-marco-MiniLM-L6-v2](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2) | sentence-transformers | 23M | 91 MB | Cross-encoder that re-ranks retrieved chunks | Apache-2.0 | 37, 38 |

</details>

<details>
<summary><b>Vision models</b>: from CNNs to vision-language models and diffusion</summary>

| Model | Maker | Params | Download | What it does in the course | Licence | Lec |
|:--|:--|:--:|--:|:--|:--|:--|
| [ResNet-50 (Animals-10)](https://huggingface.co/youth-ai-initiative/Animals10_Classifier_Group_4) | Youth AI Initiative | 23.5M | 94 MB | A CNN that classifies 10 animals | Apache-2.0 | 13 |
| [YOLO26n · YOLO26n-seg](https://docs.ultralytics.com/models/yolo26/) | Ultralytics | 2.6M · 3.1M | 12 MB | Real-time object detection and instance segmentation (80 COCO classes) | AGPL-3.0 | 13 |
| [YOLOE-26s-seg (+ MobileCLIP2)](https://docs.ultralytics.com/models/yoloe/) | Ultralytics | 15.3M | 285 MB | Open-vocabulary detection: finds any object you name in words | AGPL-3.0 | 13 |
| [YuNet · SFace](https://huggingface.co/opencv) | OpenCV Zoo | tiny | 39 MB | Face detection and face recognition (ONNX) | MIT · Apache-2.0 | 13 |
| [EasyOCR (CRAFT + recognisers)](https://github.com/JaidedAI/EasyOCR) | Jaided AI | – | 313 MB | Finds and reads Urdu and English text in a photo | Apache-2.0 | 13 |
| [vit-base-patch16-224](https://huggingface.co/google/vit-base-patch16-224) | Google | 87M | 346 MB | Vision Transformer: 1,000 ImageNet classes | Apache-2.0 | 13 |
| [vit-base-patch16-224-finetuned-flowers](https://huggingface.co/Hyperreallabs/vit-base-patch16-224-finetuned-flowers) | Hyperreal Labs | 86M | 343 MB | The same ViT, fine-tuned on 5 kinds of flower | Apache-2.0 | 13 |
| [clip-vit-base-patch32](https://huggingface.co/openai/clip-vit-base-patch32) | OpenAI | 151M | 605 MB | Puts images and texts in one vector space: zero-shot classification | MIT ¹ | 13 |
| [siglip2-base-patch16-224](https://huggingface.co/google/siglip2-base-patch16-224) | Google | 375M | 1.5 GB | A better CLIP: photo search by meaning with ChromaDB | Apache-2.0 | 13 |
| [vit-gpt2-image-captioning](https://huggingface.co/nlpconnect/vit-gpt2-image-captioning) | nlpconnect | 239M | 982 MB | Writes a one-line caption for a photo | Apache-2.0 | 13 |
| [Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B) | Alibaba (Qwen) | 0.87B | 1.7 GB | A small vision-language model: answers questions about images and video frames, finds objects | Apache-2.0 | 13, 14 |
| [sd-turbo](https://huggingface.co/stabilityai/sd-turbo) | Stability AI | 1.29B | 5.2 GB | Text-to-image in a single step | Stability AI Community | 13, 30 |

</details>

<details>
<summary><b>Audio and video models</b>: sound, speech and text-to-video</summary>

| Model | Maker | Params | Download | What it does in the course | Licence | Lec |
|:--|:--|:--:|--:|:--|:--|:--|
| [ast-finetuned-audioset](https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593) | MIT | 87M | 346 MB | Audio Spectrogram Transformer: names a sound (527 AudioSet classes) | BSD-3-Clause | 14 |
| [Silero VAD](https://github.com/snakers4/silero-vad) | Silero | 0.46M | in pip package | Voice activity detection: is somebody speaking? | MIT | 14 |
| [wav2vec2-base-960h](https://huggingface.co/facebook/wav2vec2-base-960h) | Meta | 94M | 378 MB | English speech-to-text, letter by letter (CTC) | Apache-2.0 | 14 |
| [clap-htsat-fused](https://huggingface.co/laion/clap-htsat-fused) | LAION | 154M | 614 MB | Puts sounds and texts in one vector space: zero-shot sound classification | Apache-2.0 | 14 |
| [whisper-base · whisper-large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo) | OpenAI | 73M · 809M | 1.9 GB | Multilingual speech recognition and translation | Apache-2.0 · MIT | 14 |
| [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) | hexgrad | 82M | 327 MB | Text-to-speech | Apache-2.0 | 14 |
| [mms-tts-urd-script_arabic](https://huggingface.co/facebook/mms-tts-urd-script_arabic) | Meta | 36M | 145 MB | Urdu text-to-speech | CC-BY-NC-4.0 | 14 |
| [OmniVoice](https://huggingface.co/k2-fsa/OmniVoice) | k2-fsa | 0.81B | 3.3 GB | Voice cloning from a few seconds of speech | CC-BY-NC | 14 |
| [text-to-video-ms-1.7b](https://huggingface.co/ali-vilab/text-to-video-ms-1.7b) | Alibaba DAMO | 1.83B | 3.7 GB | Text-to-video | CC-BY-NC-4.0 | 14 |

</details>

<details>
<summary><b>Document-understanding models</b>: layout, tables and OCR</summary>

| Model | Maker | Params | Download | What it does in the course | Licence | Lec |
|:--|:--|:--:|--:|:--|:--|:--|
| [Docling (Heron layout + TableFormer) + RapidOCR](https://github.com/docling-project/docling) | IBM · PaddleOCR | – | 562 MB | Finds the layout and tables of a PDF page and reads scanned text (OCR) | Apache-2.0 / CDLA-Permissive-2.0 | 34 |

</details>

<details>
<summary><b>Fine-tuned models published by the course</b>: loaded from the Hub, or produced by you in the fine-tuning lectures</summary>

| Model | Maker | Params | Download | What it does in the course | Licence | Lec |
|:--|:--|:--:|--:|:--|:--|:--|
| [finetuned-llama-3.2-1b-it-merged](https://huggingface.co/arif-butt/finetuned-llama-3.2-1b-it-merged) | Course | 1.24B | 2.5 GB | A fine-tuned Llama 3.2 1B, loaded from the Hub | Llama 3.2 Community (base) | 06 |
| [tinyllama-{peft,trl,unsloth}-…](https://huggingface.co/arif-butt) | Course | 1.1B | 2.2 GB | TinyLlama fine-tuned in each lecture: LoRA adapter, merged model (2.2 GB) and a Q8_0 GGUF for Ollama (1.17 GB) | Apache-2.0 | 24–26 |

</details>

**Where the downloaded files go**

| Runs with | Stored in | See what you have |
|:--|:--|:--|
| 🤗 `transformers`, `diffusers`, `sentence-transformers`, Kokoro, OmniVoice, Docling | The Hugging Face cache: `~/.cache/huggingface/hub` | `uv run hf cache ls` |
| Ollama | Ollama's model store: `~/.ollama/models` | `ollama list` |
| Ultralytics (YOLO), OpenCV, EasyOCR, AirLLM, the GGUF file of Lec_08 | The repository's `models/` folder (git-ignored) | `ls models` |

**Notes**
- 🔒 **Gated model:** open its page on Hugging Face while logged in, accept the licence, and use your `HF_TOKEN`.
- **Licences:** open weights do not always mean "use them for anything". **NC** (non-commercial) models are fine for learning but not for a product, and **AGPL-3.0** (Ultralytics) requires you to publish your own code if you ship a product with it. ¹ The CLIP model card names no licence; OpenAI's CLIP code repository is MIT-licensed.
- **Tokenizers only:** Lec_16 downloads just the tokenizer files (a few MB each) of Llama-3.1-8B-Instruct 🔒, Phi-3-mini, Qwen2-7B-Instruct, Flan-T5-small, GPT-4 (Xenova), StarCoder2-15B and Galactica-1.3B, not their weights.
- **Disk space:** everything above takes about **34 GB** in the Hugging Face cache and `models/`, plus **5.5 GB** for the four small Ollama models (12 GB with `qwen3.5`). You never need all of it at once: the largest lectures, Lec_13 and Lec_14, download about 11 to 12 GB each. Free space with `uv run hf cache rm <model-id>` and `ollama rm <model>`.
- **Hardware:** no GPU is needed to run these models. An NVIDIA or Apple-silicon GPU makes the vision-language model and image and video generation much faster, and 16 GB of RAM is recommended for Lec_13 and Lec_14 (sd-turbo alone takes about 5 GB of memory).
- Sizes are those of the weight files the notebooks load, checked on the Hugging Face Hub and the Ollama registry in December 2026.

<p align="right"><a href="#readme-top">↑ Back to top</a></p>

## Repository Structure

```
Generative-and-Agentic-AI/
├── Notebooks/                 # The 56 lecture notebooks (Lec_00 … Lec_54, plus Lec_11A)
│   ├── mcp_demo_server/       # Lec_46: the course's own MCP server (FastMCP), deployed on Render
│   ├── agent_service/         # Lec_48: an AI agent served with FastAPI and deployed on Render
│   ├── a2a_agents/            # Lec_50: A2A servers, from scratch and with the official a2a-sdk
│   └── requirements.txt       # pip / Google Colab alternative to uv (exported from uv.lock)
├── data/                      # Datasets, documents and files that the notebooks read
│   ├── audios/  videos/       # Audio and video samples for Lec_14 (audio also in Lec_30 and Lec_51)
│   └── attack_lab_lec42_43/   # The (fake-secret) attack lab of Lec_42 and Lec_43
├── images/                    # Figures embedded in the notebooks
├── models/                    # Created by Lec_08 and Lec_13 for model files (git-ignored)
├── Books/                     # Reference books
├── Research Articles/         # Supplementary reading
├── keys/                      # You create this: your .env with API keys (git-ignored)
├── pyproject.toml             # Project manifest: every library the course needs
├── uv.lock                    # Exact versions of all dependencies, for every platform
├── .python-version            # Pins the interpreter to Python 3.12
└── README.md                  # This file
```

> [!NOTE]
> The `keys/` folder is **not** in the repository: it is listed in `.gitignore` so that nobody ever commits their secrets. You create it yourself in [Step 4](#step-4-create-your-api-keys-file). Some notebooks also create working folders and files of their own (for example skill folders, sandboxes and server logs) and clean them up at the end.

## Prerequisites

**Knowledge**
- Programming in Python
- Hands-on understanding of machine learning
- Deep learning concepts are a plus

**Machine**
- macOS, Linux or Windows
- **About 10 GB of free disk space** for the environment (PyTorch and the ML stack are large), plus room for the models you download (up to about 12 GB for the largest lecture; see [disk space](#open-weight-models-that-run-on-your-machine))
- **8 GB of RAM** at least; 16 GB is recommended for the multi-modality lectures (Lec_13, Lec_14)
- A reasonable internet connection for the first install
- `git`: check with `git --version`, otherwise install it from <https://git-scm.com/downloads>

> [!TIP]
> **You do NOT need Python pre-installed.** `uv` downloads and manages the correct Python 3.12 interpreter for you.

## Quick Start

```bash
# 1. Install uv (macOS / Linux; see Step 1 for Windows)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. Clone the repository
git clone --depth 1 https://github.com/arifpucit/Generative-and-Agentic-AI.git
cd Generative-and-Agentic-AI

# 3. Build the environment (downloads Python 3.12 and all libraries)
uv sync

# 4. Create your keys file, then paste your API keys into it (see Step 4)
mkdir -p keys && touch keys/.env

# 5. Launch Jupyter Lab
uv run jupyter lab

# 6. Open Notebooks/Lec_00_(Setting_up_Lab_Environment).ipynb and run all cells
```

Each step is explained below.

## Detailed Setup

### Step 1: Install `uv`

**`uv`** is a fast Python package and project manager written in Rust. It replaces `pip`, `venv`, `pyenv` and `virtualenv` with a single tool, and downloads Python interpreters for you.

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Close and reopen your terminal**, then check:

```bash
uv --version
```

If the command is not found, your terminal has not picked up the new `PATH` yet: open a fresh one. To upgrade `uv` later, run `uv self update`.

### Step 2: Clone the Repository

The repository also contains books, research articles and many figures, so its full history is large. Cloning only the latest snapshot is much faster:

```bash
git clone --depth 1 https://github.com/arifpucit/Generative-and-Agentic-AI.git
cd Generative-and-Agentic-AI
```

Drop `--depth 1` if you want the complete history. Three files drive the next step:

| File | Purpose |
|:--|:--|
| `pyproject.toml` | The project manifest: every library this course needs |
| `uv.lock` | The lock file: the *exact* version of every direct and indirect dependency, on every platform |
| `.python-version` | Pins the interpreter to Python 3.12 |

### Step 3: Build the Virtual Environment

One command creates the virtual environment and installs everything:

```bash
uv sync
```

Because the repository ships `pyproject.toml` and `uv.lock`, `uv sync`:

1. downloads Python 3.12 if it is not on your machine yet,
2. creates a virtual environment in a hidden `.venv/` folder inside the project,
3. installs every dependency at its locked version.

> [!NOTE]
> **Be patient the first time.** It downloads several GB of ML libraries (PyTorch, Transformers, the CUDA runtime on Linux and Windows, ...) and can take **5 to 20 minutes**. Later runs are almost instant, because `uv` caches everything.

**Check the environment:**

```bash
uv run python -c "import torch, transformers, langchain; print('OK', torch.__version__)"
```

> **Why `uv sync` and not `pip install -r requirements.txt`?** `uv sync` installs from the lock file, so every student gets identical versions, and "it works on my machine" really transfers to yours. It is also much faster. `Notebooks/requirements.txt` is there for Google Colab and pip users (see [Running on Google Colab](#running-the-notebooks-on-google-colab)).

### Step 4: Create Your API Keys File

Notebooks that call a hosted model load their secrets with:

```python
load_dotenv("../keys/.env", override=True)
```

Since the notebooks live in `Notebooks/`, that path is **`keys/.env` at the root of the repository**. The `keys/` folder is git-ignored, so it is not part of the clone: **create it yourself**.

```bash
# From the root of the repository
mkdir -p keys
touch keys/.env
```

Open `keys/.env` in a text editor and paste this template, replacing each placeholder with your own key. You only need the keys of the lectures you run (see the next section).

```ini
# ==========================================================
#  Generative and Agentic AI: API Keys
#  File location: <repo-root>/keys/.env
#  NEVER commit this file. It is already excluded by .gitignore
# ==========================================================

# --- Free tiers: enough for most of the course -------------
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
HF_TOKEN=hf_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
GOOGLE_API_KEY=AIzaxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
OPENROUTER_API_KEY=sk-or-v1-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
WEATHER_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# --- Paid (pre-paid credits) -------------------------------
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# --- Optional: only if you try these extras -----------------
# CHROMA_API_KEY=<your-chroma-cloud-key>                        # Lec_29, Option D: Chroma Cloud
# OLLAMA_API_KEY=<your-ollama-key>                              # Lec_08, 44: Ollama's paid cloud models, from scripts

# --- Optional: only for the deployment lectures ------------
# DEMO_SERVER_URL=https://<your-mcp-server>.onrender.com/mcp   # Lec_47, 51, 52, 54 (default: the course's Demo-server)
# MCP_API_TOKEN=<token-of-your-mcp-server>                      # Lec_47, only if your MCP server has a token
# AGENT_URL=https://<your-agent-service>.onrender.com          # Lec_48 (default: the local service)
# AGENT_API_TOKEN=<token-of-your-agent-service>                # Lec_48 (default: my-class-token)
```

**Formatting rules for `.env` files**
- No spaces around `=`: `GROQ_API_KEY=gsk_...` ✅, not `GROQ_API_KEY = gsk_...` ❌
- No quotes around the value (unless it contains spaces)
- One key per line
- Variable names are case-sensitive and must match **exactly**

**Check that your keys are read:**

```bash
uv run python -c "
from dotenv import load_dotenv; import os
load_dotenv('keys/.env', override=True)
for k in ['GROQ_API_KEY','HF_TOKEN','GOOGLE_API_KEY','OPENROUTER_API_KEY','WEATHER_API_KEY','OPENAI_API_KEY','ANTHROPIC_API_KEY']:
    v = os.getenv(k)
    print(f'{k:<20}', 'OK  ' + v[:8] + '...' if v else 'MISSING')
"
```

> [!WARNING]
> **Keep your API keys out of git.** Never paste a key into a notebook cell, and never commit `keys/.env`. If a key is ever exposed, revoke it immediately in the provider's dashboard and create a new one.

### Step 5: Launch Jupyter Lab

Start Jupyter Lab **through `uv`**, so that it runs inside the project environment:

```bash
uv run jupyter lab
```

Jupyter Lab opens in your browser. Go into the **`Notebooks/`** folder.

**Kernel:** Jupyter Lab is installed *inside* the project environment, so the default **Python 3 (ipykernel)** kernel already uses it and sees every course library. You do not need to register a kernel. If you are asked to choose one, pick **Python 3 (ipykernel)**.

Prefer VS Code? Open the repository folder, open a notebook, and select the interpreter in `.venv/` as the kernel.

### Step 6: Verify Everything with Lec_00

Open **`Notebooks/Lec_00_(Setting_up_Lab_Environment).ipynb`**: it exists so that you can check your environment before Lecture 1.

- **Hardware check:** reports your CPU cores, RAM and whether an NVIDIA GPU is available. There is no "correct" output; no GPU is fine (the training lectures can run on Google Colab).
- **Environment health check:** checks that 109 important packages, in 12 groups, are installed, and whether PyTorch can use a GPU (`cuda`, `mps`) or only the CPU. A healthy environment ends with:

```
Important packages installed: 109/109
...
🎉 ENVIRONMENT READY: every important package is installed.
```

If a package reports `❌ NOT INSTALLED`, first re-run `uv sync` from the repository root.

<p align="right"><a href="#readme-top">↑ Back to top</a></p>

## API Keys: Accounts and Setup

You do **not** need every key on day one: get each one when a lecture needs it.

| # | Variable | Provider | Where to get it | Cost | Used in |
|:--|:--|:--|:--|:--|:--|
| 1 | `GROQ_API_KEY` | Groq | [console.groq.com/keys](https://console.groq.com/keys) | **Free tier** | Lec_07, 09, 10, 14, 30–33, 35–43, 47–54 |
| 2 | `HF_TOKEN` | Hugging Face | [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) | **Free** | Lec_06, 07, 10, 24–26, 47, 51, 54; also for the gated Llama model of Lec_21 |
| 3 | `GOOGLE_API_KEY` | Google AI Studio | [aistudio.google.com/apikey](https://aistudio.google.com/apikey) | **Free tier** | Lec_03, 14, 34 (30 optional) |
| 4 | `OPENROUTER_API_KEY` | OpenRouter | [openrouter.ai/keys](https://openrouter.ai/keys) | **Free models available** | Lec_07, 30, 40 |
| 5 | `WEATHER_API_KEY` | WeatherAPI | [weatherapi.com](https://www.weatherapi.com/signup.aspx) | **Free tier** | Lec_41, 46, 47, 51–54 |
| 6 | `OPENAI_API_KEY` | OpenAI | [platform.openai.com/api-keys](https://platform.openai.com/api-keys) | Paid (pre-paid credits) | Lec_01, 04, 05, 11, 13–15, 17, 29, 40, 42, 47, 51, 53, 54 (30 optional) |
| 7 | `ANTHROPIC_API_KEY` | Anthropic | [console.anthropic.com/settings/keys](https://console.anthropic.com/settings/keys) | Paid (pre-paid credits) | Lec_02, 09, 13, 47 (30 optional) |

> [!TIP]
> **Start with the free ones.** `GROQ_API_KEY` covers most of the agentic part of the course (Lec_39 to Lec_54), and together with `HF_TOKEN`, `GOOGLE_API_KEY` and `OPENROUTER_API_KEY` it covers the majority of all notebooks. Add the paid OpenAI and Anthropic keys when you reach the lectures that need them.

### Every key name used in the course

Only the **names** are listed here: your values go in `keys/.env` and never anywhere else.

| Name | What it is for | Lectures |
|:--|:--|:--|
| `GROQ_API_KEY`, `HF_TOKEN`, `GOOGLE_API_KEY`, `OPENROUTER_API_KEY`, `WEATHER_API_KEY`, `OPENAI_API_KEY`, `ANTHROPIC_API_KEY` | The seven main keys (table above) | see above |
| `GEMINI_API_KEY` | Another name that the Google Gen AI SDK accepts instead of `GOOGLE_API_KEY`; you need only one of the two | 03 |
| `CHROMA_API_KEY` | Chroma Cloud, the hosted vector database (optional Option D) | 29 |
| `OLLAMA_API_KEY` | Ollama's paid cloud models, used from scripts (optional; `ollama signin` does the same in a terminal) | 08, 44 |
| `DEMO_SERVER_URL`, `MCP_API_TOKEN` | The address and token of an MCP server you deployed yourself (optional; the default is the course's Demo-server) | 47, 51–54 |
| `AGENT_URL`, `AGENT_API_TOKEN` | The address and token of the agent service you deployed on Render (optional) | 48 |
| `A2A_API_KEY` | The shared key of the A2A servers; the notebook sets it for you | 50 |

> [!NOTE]
> `DEMO_API_KEY` in the attack lab of Lec_42, Lec_43 and Lec_53 is a **fake** key, planted as bait for the agent: it is not a key you need.

### How to obtain each key

<details>
<summary><b>1. Groq: free and fast inference (the most used key of the course)</b></summary>

1. Go to <https://console.groq.com> and sign up with Google, GitHub or email.
2. In the left sidebar click **API Keys** → **Create API Key**.
3. Give it a name (e.g. `genai-course`) and click **Submit**.
4. **Copy the key immediately**: it is shown only once.
5. Paste it into `keys/.env` as `GROQ_API_KEY=gsk_...`

No credit card is needed. The free tier has per-minute and per-day token limits (see [Free Tiers and Rate Limits](#free-tiers-rate-limits-and-shared-servers)).
</details>

<details>
<summary><b>2. Hugging Face: free, for models, datasets and Spaces</b></summary>

1. Create an account at <https://huggingface.co/join>.
2. Go to **Settings → Access Tokens** (<https://huggingface.co/settings/tokens>) and click **Create new token**.
3. Choose the **Write** token type: Lec_10 (deploying to Spaces) and the fine-tuning lectures push to the Hub.
4. Name it, click **Create token** and copy it.
5. Paste it into `keys/.env` as `HF_TOKEN=hf_...`

> Some models (e.g. Llama, Gemma) are **gated**: visit the model page while logged in and accept its licence before your token can download it.
</details>

<details>
<summary><b>3. Google AI Studio: free tier for Gemini</b></summary>

1. Go to <https://aistudio.google.com/apikey> and sign in with a Google account.
2. Click **Create API key** and choose (or let it create) a Google Cloud project.
3. Paste the key into `keys/.env` as `GOOGLE_API_KEY=AIza...`

No billing is required for the course notebooks.
</details>

<details>
<summary><b>4. OpenRouter: one key for hundreds of models, many of them free</b></summary>

1. Sign up at <https://openrouter.ai>.
2. Go to **Keys** (<https://openrouter.ai/keys>) → **Create Key**, name it and copy it.
3. Paste it into `keys/.env` as `OPENROUTER_API_KEY=sk-or-v1-...`

Models whose id ends in `:free` cost nothing, with daily request limits. Lec_07 compares OpenRouter with the Groq and Hugging Face routers.
</details>

<details>
<summary><b>5. WeatherAPI: free tier for the tool-calling demos</b></summary>

1. Sign up at <https://www.weatherapi.com/signup.aspx> (free, no credit card) and verify your email.
2. Your API key is shown on the dashboard after login.
3. Paste it into `keys/.env` as `WEATHER_API_KEY=...`

It is the example external tool that the agents call in Lec_41 and the framework lectures.
</details>

<details>
<summary><b>6. OpenAI: paid, requires billing</b></summary>

1. Create an account at <https://platform.openai.com> and verify your phone number.
2. Go to **Settings → Billing**, add a payment method and buy credits (a **$5** top-up is plenty for this course).
3. Go to **API keys** → **Create new secret key**, and copy it immediately.
4. Paste it into `keys/.env` as `OPENAI_API_KEY=sk-proj-...`

> **Note:** A ChatGPT Plus subscription does **not** include API credits: they are billed separately.
</details>

<details>
<summary><b>7. Anthropic: paid, requires credits</b></summary>

1. Create an account at <https://console.anthropic.com> and verify your email and phone number.
2. Go to **Settings → Billing** and buy credits (**$5** is enough for the course).
3. Go to **Settings → API Keys** → **Create Key**, and copy it immediately.
4. Paste it into `keys/.env` as `ANTHROPIC_API_KEY=sk-ant-...`

> **Note:** A Claude Pro subscription does **not** include API credits: they are billed separately.
</details>

<p align="right"><a href="#readme-top">↑ Back to top</a></p>

## Optional Tools for Specific Lectures

Most notebooks need nothing beyond `uv sync` and your API keys. A few lectures use software or accounts that you set up separately. Install them only when you reach those lectures.

| Tool / account | Needed for | How to get it |
|:--|:--|:--|
| **Google Colab** and **Kaggle** (free GPUs) | Lec_05 (both), the training lectures Lec_24–26 (Colab) | <https://colab.research.google.com> with a Google account; <https://www.kaggle.com> (its GPU needs a phone-verified account) |
| **Ollama** | Lec_08 (local LLMs), Lec_09, 11 and 30 (local models in apps and LangChain), Lec_11A (`ollama launch` for coding agents), Lec_24–26 (running your fine-tuned GGUF), Lec_44 (Claude Desktop with Ollama models); optional in Lec_12 | <https://ollama.com/download>, then e.g. `ollama pull llama3.2:1b` |
| **Claude Code** | Lec_11A (coding agents) | macOS/Linux: `curl -fsSL https://claude.ai/install.sh \| bash` · Windows (PowerShell): `irm https://claude.ai/install.ps1 \| iex` (see <https://code.claude.com/docs/en/setup>); needs a Claude subscription or an Anthropic Console account. Without one, Lec_11A shows how to run it on open models through Ollama |
| **VS Code, GitHub CLI, Git LFS, Freebuff** (a free coding agent) | Lec_00 (its Step 1 installs them) | The install commands for macOS and Windows are in Lec_00, Section 2, Step 1 |
| **Claude Desktop** | Lec_44, 45, 46, 49 (MCP servers and skills in a chat app) | <https://claude.ai/download> |
| **Node.js (LTS, 22.19 or newer)** | Lec_44–47 (`npx`-based MCP servers, the MCP Inspector) | <https://nodejs.org> |
| **Docker Desktop** (or OrbStack / Colima) and Docker's **`sbx`** | Lec_43 (agents in containers and microVM sandboxes), Lec_53 Example 5 (Docker only) | <https://www.docker.com/products/docker-desktop/>; `sbx`: `brew install docker/tap/sbx` (macOS) or `winget install Docker.sbx` (Windows) |
| **GitHub** and **Render** accounts | Lec_10 (Render alternative to Spaces), Lec_46 (deploying an MCP server), Lec_48 (deploying an agent service) | <https://github.com/signup>, <https://render.com> (free plan) |
| **MySQL Server** + Workbench | Lec_27 | <https://dev.mysql.com/downloads/> |
| **MongoDB** + `mongosh` + Compass | Lec_28 | [MongoDB Community Server](https://www.mongodb.com/try/download/community) on `localhost:27017`, or a free [Atlas](https://www.mongodb.com/atlas) cluster |
| **ffmpeg** | Lec_14 (audio processing) | macOS: `brew install ffmpeg` · Ubuntu/Debian: `sudo apt install ffmpeg` · Windows: [download](https://ffmpeg.org/download.html) and add it to `PATH` |
| **Playwright browser** | Lec_40 (browser automation bonus) | `uv run playwright install chromium` |
| **NLTK data** | Lec_16 (classical tokenizers) | `uv run python -c "import nltk; nltk.download('punkt_tab')"` |

> [!TIP]
> **No GPU?** That is fine. Everything except the training runs of Lec_24 to Lec_26 works on a CPU. For those, use Google Colab with a free T4 GPU (Lec_05 shows how); Lec_26 (Unsloth) in particular expects Linux with an NVIDIA GPU.

<p align="right"><a href="#readme-top">↑ Back to top</a></p>

## Running the Notebooks on Google Colab

Any notebook can be opened directly from GitHub in Colab:

```
https://colab.research.google.com/github/arifpucit/Generative-and-Agentic-AI/blob/main/Notebooks/<notebook-file-name>.ipynb
```

Colab does not have the course environment, so install what a notebook needs in its first cell (the training notebooks Lec_25 and Lec_26 already contain their install cells), or install the whole course stack from the exported requirements (this takes several minutes):

```python
!git clone --depth 1 https://github.com/arifpucit/Generative-and-Agentic-AI.git
%cd Generative-and-Agentic-AI/Notebooks
!pip install -q -r requirements.txt
```

Store your API keys in Colab's **Secrets** panel (🔑 icon) instead of a `.env` file; Lec_05 walks you through it.

## Free Tiers, Rate Limits and Shared Servers

- **Groq free tier.** Each model has its own limits, for example about **8,000 tokens per minute and 200,000 tokens per day** for `openai/gpt-oss-20b` and `openai/gpt-oss-120b`. Agent notebooks resend the whole conversation on every step, so one full run of a long agent notebook can use a large part of a day's quota. The notebooks retry automatically after a per-minute `429`; after a per-day `429`, wait until the next day or switch to the other model.
- **Shared MCP servers on Render.** Lec_46 onwards use a Demo-server and two travel servers (flights, hotels) on Render's free plan. They **sleep when idle**: the first call can take up to a minute. The flight and hotel servers call third-party APIs whose free quotas are **shared by the whole class**: run those cells once, not in a loop.
- **Servers started by notebooks.** Lec_08 (port 8000), Lec_42 and Lec_43 (an "attacker" server on 8765), Lec_46 (the MCP Inspector on 6274 and a server on 8000), Lec_48 (8000), Lec_50 (8000 and 9001–9003) and Lec_53 (`langgraph dev` on 2024) start local servers. Before closing the notebook, run its **Clean up** section, or in Lec_46 stop the running cell.

## Daily Workflow

You run `uv sync` once. From then on:

```bash
cd Generative-and-Agentic-AI
uv run jupyter lab
```

When new notebooks are published or a library is added, refresh your copy:

```bash
git pull      # the latest notebooks and dependency files
uv sync       # bring your environment in line with uv.lock
```

Your `keys/.env` and `.venv/` are git-ignored, so `git pull` never overwrites your API keys or your environment.

If `git pull` stops with *"Your local changes to the following files would be overwritten by merge"*, you saved changes in a course notebook. Keep your version under a new name, bring the course's version back, and pull again:

```bash
cp "Notebooks/<notebook>.ipynb" "Notebooks/<notebook>_mine.ipynb"    # keep your version (Windows: copy)
git restore Notebooks/                                               # bring back the course's notebooks
git pull                                                             # now it works
```

**Useful `uv` commands**

```bash
uv run jupyter lab                  # start Jupyter Lab
uv run python my_script.py          # run a script inside the environment
uv add <package>                    # add a library (updates pyproject.toml and uv.lock)
uv remove <package>                 # remove a library
uv tree                             # show the dependency tree
uv cache clean                      # clear the download cache
```

You can still activate the environment the traditional way, with `source .venv/bin/activate` (macOS/Linux) or `.venv\Scripts\activate` (Windows), but `uv run` is safer, because it keeps the environment in sync first.

## Troubleshooting

| Problem | Fix |
|:--|:--|
| `uv: command not found` | Close and reopen your terminal so it picks up the new `PATH`. |
| `uv sync` fails midway | Run it again: it resumes from the cache. If it still fails, run `uv cache clean` and then `uv sync`. |
| `git pull` stops: *Your local changes ... would be overwritten by merge* | You saved changes in a course notebook: copy it under a new name, run `git restore Notebooks/`, then `git pull` (see [Daily Workflow](#daily-workflow)). |
| A notebook cannot find a library | Launch Jupyter with `uv run jupyter lab` **from inside the repository folder**, use the **Python 3 (ipykernel)** kernel, and run `git pull` + `uv sync` if the library was added recently. |
| `os.getenv()` returns `None` / "API key not set" | The file must be `keys/.env` at the repository root (not `Notebooks/keys/.env`), the names must match exactly, with no spaces around `=`. Then **restart the kernel**. |
| `AuthenticationError` / `401` from a provider | The key is wrong, revoked or out of credits. Create a new one and check your balance. |
| `RateLimitError` / `429` | You hit a free-tier limit. Wait a minute (per-minute limit) or until tomorrow (per-day limit), or switch to another model or provider. |
| `insufficient_quota` from OpenAI | No credits: add a payment method and buy credits. |
| Gated model download fails (`403`) on Hugging Face | Accept the model's licence on its page while logged in, and use a token with **Write** scope. |
| `ollama: connection refused` | Start Ollama (the app, or `ollama serve`) and pull the model first, e.g. `ollama pull llama3.2:1b`. |
| `pymongo.errors.ServerSelectionTimeoutError` | MongoDB is not running: start it, or use your Atlas connection string. |
| Audio cells fail with an `ffmpeg` error | Install the real ffmpeg program (see [Optional Tools](#optional-tools-for-specific-lectures)); the PyPI package `ffmpeg` is not the encoder. |
| A Render MCP server or agent service is slow or times out | Free Render services sleep when idle: the first call can take up to a minute. Run the cell again. |
| `address already in use` when a notebook starts a server | A server from an earlier run is still running: run that notebook's **Clean up** section, or restart the kernel. |
| `docker: command not found` / `sbx is not installed` (Lec_43) | Install and start Docker Desktop (or OrbStack/Colima), and install `sbx` (see [Optional Tools](#optional-tools-for-specific-lectures)). |
| Out of disk space during `uv sync` | The full stack needs about 10 GB. Free some space and run `uv sync` again. |
| Want a clean start | Delete the `.venv/` folder and run `uv sync` again. |

<p align="right"><a href="#readme-top">↑ Back to top</a></p>

## Contributing

Found a problem or have a suggestion? Feel free to:

- open an issue,
- submit a pull request, or
- contact the instructor.

## Meet Your Instructor

**Dr. Muhammad Arif Butt**<br/>
Assistant Professor, Department of Data Science, University of the Punjab, Lahore

<table>
<tr><td><b>Education</b></td><td>Graduate of the Pakistan Military Academy, Kakul<br/>MPhil Computer Science, University of the Punjab, Lahore<br/>PhD Computer Science, University of the Punjab, Lahore</td></tr>
<tr><td><b>Experience</b></td><td>Pakistan Army: field, staff and instructional posts<br/>Assistant Professor, Department of Data Science<br/>Founder of <a href="https://excaliat.com/en">Excaliat</a> and of <a href="https://falconhunt.org/">FalconHunt</a><br/>Co-Founder of <a href="https://tboxsolutionz.com/">Tbox Solutionz</a></td></tr>
<tr><td><b>Research interests</b></td><td>Embedded and real-time operating systems<br/>Vulnerability analysis, binary exploitation and exploit development<br/>AI-driven cybersecurity and securing AI systems</td></tr>
<tr><td><b>Connect</b></td><td><a href="mailto:arif@pucit.edu.pk">arif@pucit.edu.pk</a> &nbsp;·&nbsp; <a href="https://arifbutt.me">Website</a> &nbsp;·&nbsp; <a href="https://youtube.com/learnwitharif">YouTube</a> &nbsp;·&nbsp; <a href="https://github.com/arifpucit">GitHub</a> &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/dr-arif-butt/">LinkedIn</a> &nbsp;·&nbsp; <a href="https://huggingface.co/arif-butt">Hugging Face</a></td></tr>
</table>

## License

This repository is for educational purposes. Please respect academic integrity guidelines when you use this code for assignments or projects. The books and research articles in this repository belong to their respective authors and publishers.

<p align="center"><b>If this repository helps you, please give it a star.</b><br/>Happy learning, and keep building.</p>

<p align="right"><a href="#readme-top">↑ Back to top</a></p>
