# 🏥 AgentCare AI

> **An AI-powered Healthcare Appointment Assistant built with LangGraph, FastAPI, Streamlit, Groq LLM, and SQLAlchemy.**

AgentCare AI enables patients to interact using natural language to search doctors, check appointment slots, book appointments, view appointments, cancel bookings, and reschedule appointments—all through a conversational AI interface.

---

## ✨ Features

- 🔍 Search doctors by specialization
- 📅 View available appointment slots
- ✅ Book appointments
- 📖 View booked appointments
- ❌ Cancel appointments
- 🔄 Reschedule appointments
- 💬 Conversational AI experience
- 🧠 Context-aware conversations using LangGraph Memory
- 🌐 REST API built with FastAPI
- 🎨 Interactive Streamlit Web UI

---

# 🏗️ System Architecture

```
                    +----------------------+
                    |     Streamlit UI     |
                    +----------+-----------+
                               |
                               |
                               v
                    +----------------------+
                    |      FastAPI API     |
                    +----------+-----------+
                               |
                               |
                               v
                +-------------------------------+
                |     LangGraph Workflow        |
                +---------------+---------------+
                                |
          +---------------------+----------------------+
          |                     |                      |
          v                     v                      v
  Coordinator Agent       Tool Execution       Response Agent
                                |
                                |
                                v
                    SQLAlchemy + SQLite Database
```

---

# 🤖 Agent Workflow

```
START
   │
   ▼
Coordinator Agent
   │
   ▼
Intent Classification
   │
   ▼
Route Request
   │
   ├────────► Search Doctor
   │
   ├────────► Search Slots
   │
   ├────────► Book Appointment
   │
   ├────────► View Appointments
   │
   ├────────► Cancel Appointment
   │
   └────────► Reschedule Appointment
               │
               ▼
        Response Agent
               │
               ▼
              END
```

---

# 📂 Project Structure

```
healthcare-agentic-ai/
│
├── app/
│   ├── agents/
│   ├── api/
│   ├── config/
│   ├── database/
│   ├── graph/
│   ├── models/
│   ├── schemas/
│   ├── state/
│   └── tools/
│
├── data/
│
├── streamlit_app.py
├── pyproject.toml
├── README.md
└── .env
```

---

# 🚀 Quick Start

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/<your-username>/healthcare-agentic-ai.git

cd healthcare-agentic-ai
```

---

## 2️⃣ Install UV (if not installed)

### Windows

A. Windows (10/11) - The Robust Way

Open PowerShell as Administrator and run:
```bash
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

B. Windows Alternative (WinGet)

If you prefer a package manager:
```bash
winget install --id astral-sh.uv -e
```
⚠ If WinGet is missing: Most modern Windows systems have it. If not, install the "App Installer" from the
Microsoft Store, or run: Add-AppxPackage -RegisterByFamilyName -MainPackage
Microsoft.DesktopAppInstaller_8wekyb3d8bbwe

### macOS / Linux

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Verify installation

```bash
uv --version
```

---

## 3️⃣ Install Dependencies

```bash
uv sync
```

---

## 4️⃣ Configure Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
```

Get a free API key from:

https://console.groq.com/keys

---

## 5️⃣ Database Setup

If the SQLite database is already included in the repository, no setup is required.

Otherwise, run your database initialization script before starting the application.

---

## 6️⃣ Run FastAPI Backend

```bash
uv run uvicorn app.main:app --reload
```

Backend URL

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

## 7️⃣ Run Streamlit UI

Open another terminal.

```bash
uv run streamlit run streamlit_app.py
```

Open

```
http://localhost:8501
```

---

# 💬 Example Prompts

Try asking:

```
Find me a cardiologist
```

```
Show available slots
```

```
Book the first slot
```

```
Show my appointments
```

```
Cancel my appointment
```

```
Reschedule my appointment
```

---

# 🤖 AI Agents

## Coordinator Agent

Responsible for:

- Intent Classification
- Specialization Extraction
- Appointment ID Extraction
- Request Routing

Supported Intents

- SEARCH_DOCTOR
- SEARCH_SLOT
- BOOK_APPOINTMENT
- VIEW_APPOINTMENTS
- CANCEL_APPOINTMENT
- RESCHEDULE_APPOINTMENT

---

## Tool Nodes

The workflow contains dedicated nodes for:

- Doctor Search
- Slot Search
- Booking
- View Appointment
- Cancel Appointment
- Reschedule Appointment

---

## Response Agent

Converts structured tool outputs into natural language responses.

Example

Input

```json
{
  "appointment_id": 4,
  "status": "BOOKED"
}
```

Output

```
Your appointment has been booked successfully.

Appointment ID: 4
```

---

# 💾 Conversation Memory

LangGraph MemorySaver maintains conversational context.

The assistant remembers:

- Selected specialization
- Selected doctor
- Selected slot
- Appointment ID

Example

User

```
Find me a cardiologist
```

Assistant

```
Dr. Sharma is available.
```

User

```
Show available slots
```

The assistant understands that the user is referring to the previously selected cardiologist.

---

# 🗄️ Database

SQLite + SQLAlchemy

Main Tables

- Patients
- Doctors
- AppointmentSlots
- Appointments

---

# 📡 API

### POST `/chat`

Request

```json
{
    "message": "Find me a cardiologist",
    "patient_id": 1,
    "thread_id": "user1"
}
```

Response

```json
{
    "response": "Dr. Sharma (Cardiology) is available. Would you like to check available slots?"
}
```

---

# 🛠️ Technology Stack

| Layer | Technology |
|--------|------------|
| Frontend | Streamlit |
| Backend | FastAPI |
| AI Framework | LangGraph |
| LLM | Groq GPT-OSS-20B |
| ORM | SQLAlchemy |
| Database | SQLite |
| Environment | UV |

---

# 📸 Screenshots

Add screenshots of:

- Streamlit Chat Interface
- Swagger UI
- Doctor Search
- Slot Search
- Appointment Booking
- View Appointments
- Reschedule Appointment

---

# 🚀 Future Enhancements

- 🔐 User Authentication
- 📄 Medical Document Upload
- 🧾 OCR Support
- 🎙️ Voice Assistant
- 🌍 Multi-language Support
- 🧠 RAG with Patient Records
- ☁️ Cloud Deployment
- 🏥 Hospital Information System Integration

---

# 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a Pull Request

---

# 📄 License

This project is developed for educational, learning, and demonstration purposes.

---

# 👨‍💻 Developed By

**Rishikesh Sarma**

Built with ❤️ using LangGraph, FastAPI, Streamlit, SQLAlchemy, and Groq.