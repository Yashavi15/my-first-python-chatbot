import tkinter as tk
from tkinter import scrolledtext
import re
import random

user_name = ""

# -----------------------------
# Intent Detection
# -----------------------------
def extract_intent(user_input):
    user_input = user_input.lower()

    patterns = {
        "greeting": r"\b(hi|hello|hey)\b",
        "name": r"\b(my name is|i am)\b",
        "how_are_you": r"how are you",
        "ai": r"what is ai",
        "bfs": r"bfs",
        "dfs": r"dfs",
        "astar": r"a\*|astar",
        "csp": r"csp",
        "unification": r"unification",
        "resolution": r"resolution",
        "searching": r"searching techniques",
        "teacher": r"who teaches|faculty",
        "assistant": r"subject assistant",
        "deadline": r"formative|deadline",
        "thanks": r"thank",
        "bye": r"bye|exit"
    }

    for intent, pattern in patterns.items():
        if re.search(pattern, user_input):
            return intent

    if any(word in user_input for word in ["where", "who", "how", "what", "why"]):
        return "general"

    return "unknown"

# -----------------------------
# Responses
# -----------------------------
def get_response(intent, user_input):
    global user_name

    if intent == "name":
        match = re.search(r"(my name is|i am) (\w+)", user_input.lower())
        if match:
            user_name = match.group(2).capitalize()
            return f"Nice to meet you, {user_name}!"

    name_part = f"{user_name}, " if user_name else ""

    responses = {
        "greeting": [f"Hello {user_name}!" if user_name else "Hello!"],
        "how_are_you": ["I'm doing great! Ready to help you with BAI."],
        "ai": [name_part + "AI is the simulation of human intelligence in machines."],
        "bfs": [name_part + "BFS explores nodes level by level and guarantees shortest path."],
        "dfs": [name_part + "DFS explores deep into a path before backtracking."],
        "astar": [name_part + "A* is an informed search algorithm using heuristic for optimal path."],
        "csp": [name_part + "CSP solves problems with constraints like scheduling."],
        "unification": [name_part + "Unification matches patterns and variables in logic."],
        "resolution": [name_part + "Resolution is used in logic to prove statements true."],
        "searching": [name_part + "Searching techniques include BFS, DFS and A* algorithms."],
        "teacher": ["BAI is taught by Jagruti Jadhav ma'am and Ankita ma'am."],
        "assistant": ["Subject assistant is Jagruti Jadhav ma'am and Ankita ma'am."],
        "deadline": ["Formative assessment deadline is 25th April 2026."],
        "thanks": [f"You're welcome {user_name}!" if user_name else "You're welcome!"],
        "bye": [f"Goodbye {user_name}!" if user_name else "Goodbye!"],
        "general": [
            "I'm just a virtual assistant created to help with BAI concepts 😊",
            "I'm a chatbot built for your AI subject, I don't have a physical location.",
            "I'm here to help you learn AI!"
        ],
        "unknown": ["That topic is outside BAI syllabus, but I can help with AI concepts."]
    }

    return random.choice(responses[intent])

# -----------------------------
# Chat Function
# -----------------------------
def send_message():
    user_input = entry.get()
    if not user_input.strip():
        return

    display_message(user_input, "user")

    intent = extract_intent(user_input)
    response = get_response(intent, user_input)

    root.after(300, lambda: display_message(response, "bot"))

    entry.delete(0, tk.END)

# -----------------------------
# Display Messages (Bubble Style)
# -----------------------------
def display_message(msg, sender):
    chat_area.config(state=tk.NORMAL)

    if sender == "user":
        chat_area.insert(tk.END, f"{msg}\n", "user")
    else:
        chat_area.insert(tk.END, f"{msg}\n", "bot")

    chat_area.config(state=tk.DISABLED)
    chat_area.yview(tk.END)

# -----------------------------
# Clear
# -----------------------------
def clear_chat():
    chat_area.config(state=tk.NORMAL)
    chat_area.delete(1.0, tk.END)
    chat_area.config(state=tk.DISABLED)

# -----------------------------
# GUI
# -----------------------------
root = tk.Tk()
root.title("BAI Chatbot")
root.geometry("520x650")
root.configure(bg="#0b141a")

root.lift()
root.attributes('-topmost', True)
root.after(100, lambda: root.attributes('-topmost', False))

chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, state=tk.DISABLED,
                                      bg="#0b141a", fg="white", font=("Arial", 12), bd=0, padx=10, pady=10)
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Bubble styles
chat_area.tag_config("user", background="#005c4b", foreground="white", justify='right', spacing3=10)
chat_area.tag_config("bot", background="#202c33", foreground="white", justify='left', spacing3=10)

# Welcome message
chat_area.config(state=tk.NORMAL)
chat_area.insert(tk.END, "Hello! I am your BAI Assistant. What's your name?\n\n", "bot")
chat_area.config(state=tk.DISABLED)

bottom_frame = tk.Frame(root, bg="#202c33")
bottom_frame.pack(fill=tk.X, padx=10, pady=10)

entry = tk.Entry(bottom_frame, font=("Arial", 14), bg="#2a3942",
                 fg="white", insertbackground="white", bd=0)
entry.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10), ipady=10)

send_btn = tk.Button(bottom_frame, text="Send", command=send_message,
                     bg="#00a884", fg="white", font=("Arial", 12, "bold"), bd=0, padx=15, pady=5)
send_btn.pack(side=tk.RIGHT)

clear_btn = tk.Button(root, text="Clear Chat", command=clear_chat,
                      bg="#ff4444", fg="white", font=("Arial", 10, "bold"), bd=0, padx=10, pady=5)
clear_btn.pack(pady=5)

root.bind('<Return>', lambda event: send_message())

root.mainloop()