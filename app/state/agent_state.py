from typing import TypedDict, Optional


class AgentState(TypedDict):

    # Current user message
    user_message: str

    # Coordinator output
    intent: Optional[str]
    specialization: Optional[str]
    appointment_id: Optional[int]

    # Tool execution
    tool_name: Optional[str]
    tool_input: Optional[dict]
    tool_result: Optional[object]

    # Assistant response
    response: Optional[str]

    # -------- Memory --------

    remembered_doctor: Optional[dict]

    remembered_slot: Optional[dict]

    remembered_specialization: Optional[str]