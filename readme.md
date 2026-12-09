# Local LLM Chatbot (`llama.cpp` + Python)

* **Branch (`main`):** Includes single-session conversation memory (`chat` list in `chatbot/app.py`) and timestamped session logging (`file_<YYYYMMDD_HHMMSS>.txt`) on top of the containerized `llama.cpp` setup.
* **Two-Container Setup (`docker-compose.yml`):**
  * `local-llm-server` (`llm-server/Dockerfile`): Runs `ghcr.io/ggml-org/llama.cpp:server` with `["--model", "/models/Qwen3-4B-Q4_K_M.gguf"]` on port `8080`, mounting `./models` read-only at `/models:ro`.
  * `local-chatbot` (`chatbot/Dockerfile`): Runs `python:3.14-slim`, installs `curl` and `requests` (`chatbot/requirements.txt`), and runs `app.py` with `stdin_open: true` and `tty: true`.
* **Isolated Network:** Both containers run on `chatbot-network` (`driver: bridge`, `internal: true`), blocking external internet traffic at runtime.
* **Client Behavior (`chatbot/app.py`):** Interactive CLI loop (`exit` or `Ctrl+C` to quit) that maintains an in-memory `chat` history for the active session, posts to `http://llm-server:8080/v1/chat/completions` (`"stream": False`, `temperature: 0.7`, `max_tokens: 1024`, `timeout: 300`), and writes `Session Start`, `User:` / `Assistant:` turns, and `Session End` to a timestamped log file.

## Clone & Run Locally

* **1. Clone the `main` branch:**
  ```bash
  git clone -b main --single-branch https://github.com/Aniket-d-d/session-management-on-local-llm.git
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

## Next Steps to Build On

* **Context-window trimming:** Monitor token usage (`usage.prompt_tokens`) and trim older turns before reaching the slot context limit (`40,960` tokens).
* **Multi-session & error resilience:** Add session IDs, resume saved logs, or handle failed requests cleanly without leaving orphaned turns in `chat`.

## Files in This Branch

* `docker-compose.yml` — Service and `internal: true` bridge network definitions.
* `models/` — Local directory for `.gguf` model files.
* `llm-server/Dockerfile` — `llama.cpp` server image and model command.
* `chatbot/Dockerfile` — Python client image, `curl`, `requests`, and `app.py` entrypoint.
* `chatbot/requirements.txt` — Python packages (`requests`).
* `chatbot/app.py` — Interactive CLI client with single-session memory and timestamped file logging.
