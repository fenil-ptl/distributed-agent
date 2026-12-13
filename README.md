# Distributed Voice Agents

A voice-agent example built with ZeroRuntime. It runs a front-desk agent and a separate booking agent that communicate through remote agent handoffs.

**Python | ZeroRuntime | Deepgram STT | Google LLM | Cartesia TTS**

## Agent flow

1. `front_desk.py` starts the `front_desk` agent, which greets callers and handles general questions.
2. When a caller wants to book a trip, the front desk transfers them to the remote `booking` agent with a short summary.
3. `booking.py` starts the `booking` agent, which asks where and when the caller wants to travel.
4. Once booking is done, the booking agent can transfer the caller back to `front_desk`.

If the booking agent cannot be reached, the front desk reports that it is unavailable and offers to help another way.

## Requirements

- Python 3.10 or later
- ZeroRuntime configured to connect and route between both agent IDs
- Credentials for Deepgram, Google, and Cartesia

## Setup

Open a terminal in this folder and create a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the project's Python imports:

```powershell
python -m pip install zeroruntime python-dotenv
```

Create a `.env` file in this folder and configure the ZeroRuntime connection settings and provider credentials required by your environment. Keep real credentials private; `.env` is ignored by Git.

## Run

Start each agent in its own terminal, with the virtual environment active and `.env` configured in both:

**Terminal 1 — Front desk**

```powershell
python front_desk.py
```

**Terminal 2 — Booking**

```powershell
python booking.py
```

Each entry point sets `ZERORUNTIME_AGENT_ID` to its corresponding ID (`front_desk` or `booking`) before calling `zeroruntime.serve`. Both agents must be running and reachable through the configured ZeroRuntime deployment for remote transfers to work.

## Project structure

```text
distributed-agent/
|-- front_desk.py  # Front desk agent and remote booking handoff
|-- booking.py     # Booking agent and return handoff
|-- .env           # Local settings and credentials (not committed)
|-- .gitignore
|-- README.md
```

## Implementation notes

- Both agents use Deepgram for speech recognition, Google for language-model inference, and Cartesia for speech synthesis.
- Remote communication uses ZeroRuntime's `RemoteAgent` and `transfer_to` APIs.
- Remote transfer failures are handled with `RemoteAgentError`.
