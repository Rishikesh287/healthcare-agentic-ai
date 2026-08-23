from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
import json
import re

from app.config.settings import settings


llm = ChatGroq(
    api_key=settings.GROQ_API_KEY,
    model="openai/gpt-oss-20b",
    temperature=0
)


def coordinator(user_message: str):

    prompt = f"""
You are the coordinator agent for a hospital AI assistant.

Your job is ONLY to classify the user's intent.

Possible intents:

1. SEARCH_DOCTOR
2. SEARCH_SLOT
3. BOOK_APPOINTMENT
4. VIEW_APPOINTMENTS
5. CANCEL_APPOINTMENT
6. RESCHEDULE_APPOINTMENT

Rules:

- If the user wants to find a doctor, return SEARCH_DOCTOR.
- If the user asks for available slots, timings, schedule, or availability, return SEARCH_SLOT.
- If the user wants to book an appointment or book a slot, return BOOK_APPOINTMENT.
- If the user wants to see their appointments, upcoming appointments, booked appointments, appointment history, or asks "What are my appointments?", return VIEW_APPOINTMENTS.
- If the user wants to cancel an appointment, return CANCEL_APPOINTMENT.
- If the user wants to reschedule, change, move, postpone, or shift an appointment, return RESCHEDULE_APPOINTMENT.
- If the user says:
  - Book it
  - Book this slot
  - Book the first slot
  - Book that slot
  - Confirm booking
  return BOOK_APPOINTMENT.

- Extract specialization if it is explicitly mentioned.
- Extract appointment_id if the user specifies an appointment number.
- appointment_id must be an integer.
- If no specialization is mentioned, omit the field.

Return ONLY valid JSON.

Allowed fields:
- intent
- specialization
- appointment_id

Example 1

User:
Find me a cardiologist

Output:
{{
    "intent": "SEARCH_DOCTOR",
    "specialization": "Cardiology"
}}

Example 2

User:
Show available slots for a cardiologist

Output:
{{
    "intent": "SEARCH_SLOT",
    "specialization": "Cardiology"
}}

Example 3

User:
Book an appointment with a cardiologist

Output:
{{
    "intent": "BOOK_APPOINTMENT",
    "specialization": "Cardiology"
}}

Example 4

User:
Book the first slot

Output:
{{
    "intent": "BOOK_APPOINTMENT"
}}

Example 5

User:
Book it

Output:
{{
    "intent": "BOOK_APPOINTMENT"
}}

Example 6

User:
Show my appointments

Output:
{{
    "intent": "VIEW_APPOINTMENTS"
}}

Example 7

User:
What are my upcoming appointments?

Output:
{{
    "intent": "VIEW_APPOINTMENTS"
}}

Example 8

User:
Cancel appointment 2

Output:
{{
    "intent": "CANCEL_APPOINTMENT",
    "appointment_id": 2
}}

Example 9

User:
Cancel appointment 15

Output:
{{
    "intent": "CANCEL_APPOINTMENT",
    "appointment_id": 15
}}

Example 10

User:
Reschedule appointment 3

Output:
{{
    "intent": "RESCHEDULE_APPOINTMENT",
    "appointment_id": 3
}}

Example 11

User:
Move appointment 5

Output:
{{
    "intent": "RESCHEDULE_APPOINTMENT",
    "appointment_id": 5
}}

User:
{user_message}
"""

    response = llm.invoke(
        [HumanMessage(content=prompt)]
    )

    content = response.content.strip()

    if content.startswith("```"):
        lines = content.splitlines()
        lines = lines[1:]

        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]

        content = "\n".join(lines).strip()

    print("RAW LLM OUTPUT:")
    print(content)

    result = json.loads(content)

    # Fallback extraction for appointment_id
    if (
        result.get("intent") in ["CANCEL_APPOINTMENT", "RESCHEDULE_APPOINTMENT"]
        and "appointment_id" not in result
    ):
        match = re.search(
            r"\bappointment\s+(\d+)\b",
            user_message,
            re.IGNORECASE
        )

        if match:
            result["appointment_id"] = int(match.group(1))

    return result