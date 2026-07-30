from collections import defaultdict

# Stores messages by chat_id
conversations = defaultdict(list)


def add_message(chat_id, role, content):
    conversations[chat_id].append(
        {
            "role": role,
            "content": content
        }
    )


def get_messages(chat_id):
    return conversations[chat_id]


def clear_messages(chat_id):
    conversations[chat_id] = []