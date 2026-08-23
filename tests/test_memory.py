from app.graph.workflow import workflow

config = {
    "configurable": {
        "thread_id": "user1"
    }
}

messages = [
    "Find me a cardiologist",
    "Show available slots",
    "Book the first slot"
]

for msg in messages:
    print("\n====================================")
    print("USER:", msg)

    result = workflow.invoke(
        {"user_message": msg},
        config=config
    )

    print("BOT:", result["response"])
    print("STATE:", result)