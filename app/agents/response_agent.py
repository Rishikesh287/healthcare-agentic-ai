from langchain_groq import ChatGroq

from app.config.settings import settings


llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=settings.GROQ_API_KEY,
    temperature=0
)


def generate_response(user_message: str, tool_result):

    # -------------------------
    # No Result
    # -------------------------

    if not tool_result:
        return "No matching records were found."

    # -------------------------
    # Appointment Booked
    # -------------------------

    if isinstance(tool_result, dict):

        if "appointment_id" in tool_result:

            return (
                f"✅ Your appointment has been booked successfully.\n\n"
                f"Appointment ID: {tool_result['appointment_id']}"
            )

    # -------------------------
    # List Results
    # -------------------------

    if isinstance(tool_result, list):

        first = tool_result[0]

        # -------------------------
        # View Appointments
        # -------------------------

        if "appointment_id" in first:

            response = "Your appointments:\n\n"

            for i, appointment in enumerate(tool_result, start=1):

                response += (
                    f"{i}.\n"
                    f"Doctor: {appointment['doctor_name']}\n"
                    f"Specialization: {appointment['specialization']}\n"
                    f"Date: {appointment['date']}\n"
                    f"Time: {appointment['time']}\n"
                    f"Status: {appointment['status']}\n\n"
                )

            return response.strip()

        # -------------------------
        # Doctor Search
        # -------------------------

        if "doctor_name" in first:

            return (
                f"{first['doctor_name']} "
                f"({first['specialization']}) is available.\n\n"
                f"Would you like to check available slots?"
            )

        # -------------------------
        # Slot Search
        # -------------------------

        if "slot_id" in first:

            response = "Available appointment slots:\n\n"

            for slot in tool_result:

                response += (
                    f"• {slot['date']} at {slot['time']}\n"
                )

            response += "\nWould you like me to book one of these?"

            return response

    # -------------------------
    # Fallback to LLM
    # -------------------------

    response = llm.invoke(
        f"""
User:

{user_message}

Database Result:

{tool_result}

Generate a short healthcare assistant response.

Do not invent information.
"""
    )

    return response.content.strip()