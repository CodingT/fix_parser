# FIX AI — Project Overview

## Vision

**FIX AI** is a web-based FIX (Financial Information Exchange) message log parser and viewer with AI-powered analysis capabilities. The application enables financial technology professionals to quickly parse, understand, and troubleshoot FIX messages in a human-readable format.

## Project Phases

| Phase | Focus | Status |
|-------|-------|--------|
| **Phase 1** | Web GUI — FIX Message Parser & Viewer | 🔜 Planning |
| **Phase 2** | AI Analysis Integration | 📋 Future |

---

## Phase 1 — Web GUI: FIX Message Parser & Viewer

### Problem Statement

FIX messages are transmitted as raw `tag=value` pairs separated by SOH (Start of Heading, `0x01`) delimiters, making them difficult to read and debug in their raw form. Financial professionals need a tool that:

1. Accepts raw FIX message text (pasted or uploaded)
2. Parses the `tag=value` pairs
3. Displays them in a human-readable table with:
   - **Tag Number** (e.g., `35`)
   - **Tag Description** (e.g., `MsgType`)
   - **Value** (e.g., `D`)
   - **Value Description** (e.g., `New Order - Single`)

### Reference

The design is inspired by [FIX Parser by TargetCompID](https://fixparser.targetcompid.com/), which features:
- A paste-text input area for raw FIX messages
- A **Timeline** view (message-level summary: Time, Sender, Target, Message Type, Client Order ID)
- A **Detail** view (field-level breakdown: Tag, Tag Description, Value, Value Description)
- Options to skip heartbeats and common fields

### Technology Stack

| Layer | Technology | Rationale |
|-------|-----------|-----------|
| **Backend** | Python 3.11+ / FastAPI | User preference; async, fast, modern Python web framework |
| **Frontend** | HTML / CSS / JavaScript | Simple, no build step needed; served by FastAPI |
| **FIX Parsing** | Custom parser + FIX dictionary JSON | Full control over parsing logic and tag lookups |
| **FIX Dictionary** | JSON files (FIX 4.0 – 5.0 SP2) | Sourced from open-source GitHub repos, covers tags + value enums |
| **File Upload** | FastAPI `UploadFile` | Native support for multipart file handling |

### Phase 2 — AI Analysis (Future)

- Integration with LLM APIs for automated FIX message analysis
- Issue identification (missing required fields, sequence gaps, reject reasons)
- Natural-language explanations of message flows
- Anomaly detection in message logs

---

## Non-Functional Requirements

- **Client-Side First**: Parsing should happen on the server but raw messages should never be persisted to disk
- **Performance**: Handle log files with thousands of messages
- **Responsiveness**: UI must work well on desktop screens (primary use case)
- **Security**: No data stored server-side; processing is ephemeral
