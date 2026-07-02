MAX_HISTORY = 10

history = [] # Creating a list


def add_user(message):  # A function that adds the message to list created in terms of user.
    history.append(f"User: {message}")
    trim()


def add_jarvis(message):  # A function that adds the message to list created in terms of Jarvis.
    history.append(f"Jarvis: {message}")
    trim()


def get_context():  # Joins all stored messages into a single newline-separated string.
    return "\n".join(history)


def trim():  # Keeps the list from growing forever.
    while len(history) > MAX_HISTORY * 2:  # Since each "turn" produces 2 entries (one user message + one Jarvis reply), the cap is MAX_HISTORY * 2 = 20 entries → 10 full exchanges.
        history.pop(0)  # pop(0) removes the oldest entry, one at a time, until the list is back within the limit. This is a FIFO (first-in-first-out) trimming strategy — like a sliding window over the conversation.

# This keeps only the last 10 conversation turns so your prompts don't grow indefinitely.