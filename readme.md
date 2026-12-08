# Local LLM Chatbot Exercise (`llama.cpp` + Python)

* **Starting Point (`exercise` branch):** This `exercise` branch is a minimal starter baseline for learners and students to build their own multi-turn memory and session-management system on top of a local LLM.
* **Two-Container Setup (`docker-compose.yml`):**
  * `local-llm-server` (`llm-server/Dockerfile`): Runs `ghcr.io/ggml-org/llama.cpp:server` with `["--model", "/models/Qwen3-4B-Q4_K_M.gguf"]` on port `8080`, mounting `./models` read-only at `/models:ro`.
  * `local-chatbot` (`chatbot/Dockerfile`): Runs `python:3.14-slim`, installs `curl` and `requests` (`chatbot/requirements.txt`), and runs `app.py` with `stdin_open: true` and `tty: true`.
* **Isolated Network:** Both containers run on `chatbot-network` (`driver: bridge`, `internal: true`), blocking external internet traffic at runtime.
* **Starter Client (`chatbot/app.py`):** A basic single-turn CLI loop (`exit` or `Ctrl+C` to quit) sending `"stream": False`, `temperature: 0.7`, and `max_tokens: 1024` to `http://llm-server:8080/v1/chat/completions`.

## Clone & Run Locally

* **1. Clone the `exercise` branch:**
  ```bash
  git clone -b exercise --single-branch https://github.com/Aniket-d-d/session-management-on-local-llm.git
  cd session-management-on-local-llm
  ```
* **2. Add a GGUF model:** Place any `.gguf` file of your choice inside `./models/` (excluded from Git due to large file size). Either name it `Qwen3-4B-Q4_K_M.gguf` or update `--model` in `llm-server/Dockerfile`.
* **3. Build and start the containers:**
  ```bash
  docker compose up -d --build
  ```
* **4. Start chatting in the CLI:**
  ```bash
  docker compose exec -it chatbot python app.py
  ```
* **5. Stop the stack when done:**
  ```bash
  docker compose down
  ```

## Exercise Ideas for Learners

* **In-memory context:** Store prior `user` and `assistant` turns in a `messages` list in `chatbot/app.py` so the model remembers earlier turns in a session.
* **Session persistence:** Save conversation turns (for example to timestamped files or a database) so sessions can be reviewed or resumed.
* **Context & session management:** Handle context limits (`n_ctx`), trim or summarize old turns, and support multiple or isolated sessions.

## Files in This Starter Repo

* `docker-compose.yml` — Service and `internal: true` bridge network definitions.
* `models/` — Local directory for `.gguf` model files.
* `llm-server/Dockerfile` — `llama.cpp` server image and model command.
* `chatbot/Dockerfile` — Python client image, `curl`, `requests`, and `app.py` entrypoint.
* `chatbot/requirements.txt` — Python packages (`requests`).
* `chatbot/app.py` — Basic interactive CLI client.
