# FIX Parser

A modern, web-based FIX (Financial Information Exchange) message log parser and viewer. FIX Parser turns raw, hard-to-read FIX logs into a structured, human-readable format with a highly interactive, trading-terminal-inspired interface.

![FIX Parser UI Wireframe](project_plan/06_ui_wireframe.md)

## Features

- **Multi-Message Parsing**: Seamlessly paste or upload multi-line log fragments.
- **Auto-Delimiter Detection**: Intelligently handles `SOH (\x01)`, `|`, `^A`, and `;` delimited messages automatically.
- **Rich Data Dictionary**: Built-in definitions mapping raw integer tags (e.g., `35=D`) to human-readable strings (`MsgType: New Order - Single`) dynamically detecting FIX 4.2 / FIX 4.4 routing.
- **Intelligent Detail Panels**: Split-view architecture providing sequential message timelines alongside in-depth individual tag breakdowns.

## Getting Started

### Prerequisites
- Python >= 3.10
- Pyenv (Optional, but recommended)

### Installation

1. Clone or initialize the repository.
   ```bash
   git clone <repo-url> fix_parser
   cd fix_parser
   ```

2. Activate a Python virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install project dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Build the core FIX Dictionaries (Must be done prior to running the server):
   ```bash
   python build_dictionaries.py
   ```

### Running the Application (Local)

Start the FastAPI unified web server:

```bash
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

### Running the Application (Docker)

To simplify deployment, this application is fully containerized.

**Option A: Run from Docker Hub**
You can pull the pre-built image directly from Docker Hub:
```bash
docker run -p 8000:8000 docker.io/abocman/fix-parser:0.1
```
*(View on Docker Hub: [abocman/fix-parser](https://hub.docker.com/repository/docker/abocman/fix-parser))*

**Option B: Build Locally**
1. Build the Docker image:
   ```bash
   docker build -t fix-parser .
   ```

2. Run the Docker container:
   ```bash
   docker run -p 8000:8000 fix-parser
   ```

Then open your browser and navigate to: [http://127.0.0.1:8000](http://127.0.0.1:8000)

## API Documentation

The backend service is powered by FastAPI and provides the following REST endpoints:

- **`POST /api/parse`**
  - **Payload**: `{"raw_text": "8=FIX...", "delimiter": "|"}`
  - **Description**: Parses raw text provided in the request body. Delimiter is optional (will auto-detect).
  - **Returns**: A structured JSON `ParseResult` object containing a list of enriched messages.

- **`POST /api/parse-file`**
  - **Payload**: `multipart/form-data` with a `file` field.
  - **Description**: Same as `/api/parse` but reads data directly from an uploaded `.txt`, `.log`, or `.fix` file. Limits arbitrary file uploads to 10MB to prevent memory exhaustion.

For interactive Swagger UI documentation outlining precise schema boundaries, launch the backend and visit: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Project Structure

```
fix_parser/
├── app/
│   ├── main.py                # FastAPI Application and Routes
│   ├── models/                # Pydantic Schemas/Models 
│   ├── parser/                # Parsing Logic Engine
│   └── static/                # Frontend Web Interface Layouts (HTML/CSS/JS)
├── data/
│   └── fix_dictionaries/      # Generated FIX version dictionaries
├── project_plan/              # Original specifications and architecture designs
└── tests/                     # Pytest suite
```

## Testing

Ensure your virtual environment is active, then run the test suite:

```bash
PYTHONPATH=. pytest tests/
```

This ensures parsing engine validation paths, regex headers, dictionary retrievals, and FastAPI HTTP boundary cases succeed.

## Future Plans (Phase 2)
Integrated AI analysis capabilities are slated for Phase 2 allowing automated diagnostic insights and trading sequence visualizations.
