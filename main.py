import customtkinter as ctk
from tkinter import END
from chatbot import get_bot_response

# -----------------------------
# Window Settings
# -----------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Rule Based AI Chatbot")
app.geometry("800x600")
app.resizable(False, False)

# -----------------------------
# Title
# -----------------------------
title = ctk.CTkLabel(
    app,
    text="🤖 Rule Based AI Chatbot",
    font=("Arial", 24, "bold")
)
title.pack(pady=15)

# -----------------------------
# Chat Box
# -----------------------------
chat_box = ctk.CTkTextbox(
    app,
    width=750,
    height=400,
    font=("Arial", 14)
)

chat_box.pack(pady=10)

chat_box.insert(
    END,
    "🤖 Bot: Hello! Welcome to the Rule Based AI Chatbot.\n"
    "Type 'help' to see what I can do.\n\n"
)

chat_box.configure(state="disabled")

# -----------------------------
# Input Frame
# -----------------------------
input_frame = ctk.CTkFrame(app)
input_frame.pack(pady=10)

user_entry = ctk.CTkEntry(
    input_frame,
    width=550,
    height=40,
    placeholder_text="Type your message here..."
)

user_entry.grid(row=0, column=0, padx=10)

# -----------------------------
# Send Function
# -----------------------------
def send_message():

    user_message = user_entry.get().strip()

    if user_message == "":
        return

    chat_box.configure(state="normal")

    chat_box.insert(
        END,
        f"👤 You : {user_message}\n"
    )

    bot_reply = get_bot_response(user_message)

    chat_box.insert(
        END,
        f"🤖 Bot : {bot_reply}\n\n"
    )

    chat_box.configure(state="disabled")

    chat_box.see(END)

    user_entry.delete(0, END)
    
    # -----------------------------
# Clear Chat Function
# -----------------------------
def clear_chat():
    chat_box.configure(state="normal")
    chat_box.delete("1.0", END)

    chat_box.insert(
        END,
        "🤖 Bot: Hello! Welcome to the Rule Based AI Chatbot.\n"
        "Type 'help' to see what I can do.\n\n"
    )

    chat_box.configure(state="disabled")


# -----------------------------
# Send Button
# -----------------------------
send_button = ctk.CTkButton(
    input_frame,
    text="Send",
    width=120,
    height=40,
    command=send_message
)

send_button.grid(row=0, column=1, padx=10)


# -----------------------------
# Clear Button
# -----------------------------
clear_button = ctk.CTkButton(
    app,
    text="Clear Chat",
    width=150,
    command=clear_chat
)

clear_button.pack(pady=10)


# -----------------------------
# Enter Key Support
# -----------------------------
user_entry.bind("<Return>", lambda event: send_message())


# -----------------------------
# Run Application
# -----------------------------
app.mainloop()