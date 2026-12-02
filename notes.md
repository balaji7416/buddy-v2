### UV

- uv is python's package manager
- handles versions of dependencies
- `uv run` automatically uses the project's .venv to run the files. prefer `uv run` over activing .venv manually

### installed tech for backend

- uv : package mangaer
- fastapi : python's backend framework. defiens how application handles requests.
- uvicorn : server that runs FastAPI. actually runs the application and listens for incoming requests
- httpx : htttp client. allows python code to send http requests to other applications
- pytest : testing framework
- ruff : linter and formatter

## Folder structures

### For tools

app/
└── tools/
├── registry.py
├── executor.py
│
├── filesystem/
│ ├── schemas.py -
│ ├── definition.py
│ └── service.py
│
└── applications/
├── schemas.py
├── definition.py
└── service.py

- definition.py: describes tool definitions for the LLM
- tools.py: the tools accessed
- service.py: actual implementation

- executor/dispatcher: user permission to invoke the tool
- tool: particular distination acceptable
- service: can the filesystem perform the operation
