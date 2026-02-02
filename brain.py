def think(user_input):
    user_input = user_input.lower()

    if "hello" in user_input:
        return "Hello, I am ShadowMind AI. Ready to execute."

    elif "your name" in user_input:
        return "My name is ShadowMind AI, created by Mr Sabaz Ali Khan."

    elif "time" in user_input:
        from datetime import datetime
        return datetime.now().strftime("Current time: %H:%M:%S")

    elif "exit" in user_input:
        return "shutdown"

    else:
        return "Command not recognized. Awaiting further input."
