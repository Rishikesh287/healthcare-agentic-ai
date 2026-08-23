from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

from app.state.agent_state import AgentState
from app.agents.coordinator import coordinator
from app.agents.response_agent import generate_response

from app.database.database import SessionLocal

from app.tools.doctor_tools import search_doctors
from app.tools.booking_tool import booking_workflow
from app.tools.appointment_slot_tools import search_slots
from app.tools.view_appointments_tool import view_appointments
from app.tools.cancel_appointment_tool import cancel_appointment
from app.tools.reschedule_tool import reschedule_appointment


# -------------------------
# Coordinator Node
# -------------------------

def coordinator_node(state: AgentState):

    result = coordinator(state["user_message"])

    specialization = result.get("specialization")

    if specialization is None:
        specialization = state.get("remembered_specialization")

    return {
        "intent": result.get("intent"),
        "specialization": specialization,
        "appointment_id": result.get("appointment_id")
    }


# -------------------------
# Doctor Search Node
# -------------------------

def doctor_search_node(state: AgentState):

    db = SessionLocal()

    try:

        specialization = state.get("specialization")

        results = search_doctors(
            db,
            specialization
        )

        return {
            "tool_name": "search_doctors",
            "tool_input": {
                "specialization": specialization
            },
            "tool_result": results,
            "remembered_specialization": specialization,
            "remembered_doctor": results[0] if results else None
        }

    finally:
        db.close()


# -------------------------
# Slot Search Node
# -------------------------

def slot_search_node(state: AgentState):

    db = SessionLocal()

    try:

        doctors = search_doctors(
            db,
            state.get("specialization")
        )

        if not doctors:
            return {
                "tool_name": "search_slots",
                "tool_input": {},
                "tool_result": []
            }

        doctor = doctors[0]

        slots = search_slots(
            db,
            doctor["doctor_id"]
        )

        return {
            "tool_name": "search_slots",
            "tool_input": {
                "doctor_id": doctor["doctor_id"]
            },
            "tool_result": slots,
            "remembered_slot": slots[0] if slots else None
        }

    finally:
        db.close()


# -------------------------
# Booking Node
# -------------------------

def booking_node(state: AgentState):

    db = SessionLocal()

    try:

        remembered_slot = state.get("remembered_slot")
        remembered_doctor = state.get("remembered_doctor")

        if remembered_slot and remembered_doctor:

            from app.tools.appointment_tools import book_appointment

            result = book_appointment(
                db=db,
                patient_id=state.get("patient_id") if "patient_id" in state else 1,
                doctor_id=remembered_doctor["doctor_id"],
                slot_id=remembered_slot["slot_id"]
            )

        else:

            result = booking_workflow(
                db=db,
                specialization=state.get("specialization"),
                patient_id=state.get("patient_id") if "patient_id" in state else 1
            )

        return {
            "tool_name": "booking_workflow",
            "tool_result": result
        }

    finally:
        db.close()


# -------------------------
# View Appointments Node
# -------------------------

def view_appointments_node(state: AgentState):

    db = SessionLocal()

    try:

        appointments = view_appointments(
            db=db,
            patient_id=state.get("patient_id") if "patient_id" in state else 1
        )

        return {
            "tool_name": "view_appointments",
            "tool_input": {
                "patient_id": state.get("patient_id") if "patient_id" in state else 1
            },
            "tool_result": appointments
        }

    finally:
        db.close()


# -------------------------
# Cancel Appointment Node
# -------------------------

def cancel_appointment_node(state: AgentState):

    db = SessionLocal()

    try:

        result = cancel_appointment(
            db=db,
            appointment_id=state["appointment_id"]
        )

        return {
            "tool_name": "cancel_appointment",
            "tool_input": {
                "appointment_id": state["appointment_id"]
            },
            "tool_result": result
        }

    finally:
        db.close()


# -------------------------
# Reschedule Appointment Node
# -------------------------

def reschedule_node(state: AgentState):

    db = SessionLocal()

    try:

        result = reschedule_appointment(
            db=db,
            appointment_id=state["appointment_id"]
        )

        return {
            "tool_name": "reschedule_appointment",
            "tool_input": {
                "appointment_id": state["appointment_id"]
            },
            "tool_result": result
        }

    finally:
        db.close()


# -------------------------
# Router
# -------------------------

def route_after_coordinator(state: AgentState):

    if state.get("intent") == "SEARCH_DOCTOR":
        return "doctor_search"

    elif state.get("intent") == "SEARCH_SLOT":
        return "slot_search"

    elif state.get("intent") == "BOOK_APPOINTMENT":
        return "booking"

    elif state.get("intent") == "VIEW_APPOINTMENTS":
        return "view_appointments"

    elif state.get("intent") == "CANCEL_APPOINTMENT":
        return "cancel_appointment"

    elif state.get("intent") == "RESCHEDULE_APPOINTMENT":
        return "reschedule"

    return END


# -------------------------
# Response Node
# -------------------------

def response_node(state: AgentState):

    response = generate_response(
        state["user_message"],
        state.get("tool_result", [])
    )

    return {
        "response": response
    }


# -------------------------
# Workflow Builder
# -------------------------

def build_workflow():

    graph = StateGraph(AgentState)

    # Nodes
    graph.add_node("coordinator", coordinator_node)
    graph.add_node("doctor_search", doctor_search_node)
    graph.add_node("slot_search", slot_search_node)
    graph.add_node("booking", booking_node)
    graph.add_node("view_appointments", view_appointments_node)
    graph.add_node("cancel_appointment", cancel_appointment_node)
    graph.add_node("reschedule", reschedule_node)
    graph.add_node("response", response_node)

    # Start
    graph.add_edge(START, "coordinator")

    # Routing
    graph.add_conditional_edges(
        "coordinator",
        route_after_coordinator,
        {
            "doctor_search": "doctor_search",
            "slot_search": "slot_search",
            "booking": "booking",
            "view_appointments": "view_appointments",
            "cancel_appointment": "cancel_appointment",
            "reschedule": "reschedule",
            END: END
        }
    )

    # Flow
    graph.add_edge("doctor_search", "response")
    graph.add_edge("slot_search", "response")
    graph.add_edge("booking", "response")
    graph.add_edge("view_appointments", "response")
    graph.add_edge("cancel_appointment", "response")
    graph.add_edge("reschedule", "response")

    # End
    graph.add_edge("response", END)

    return graph


memory = MemorySaver()

workflow = build_workflow().compile(
    checkpointer=memory
)