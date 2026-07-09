from responses import responses
from datetime import datetime


def get_bot_response(user_message):

    user_message = user_message.lower().strip()

    if user_message == "time":
        return datetime.now().strftime("Current Time : %I:%M %p")

    elif user_message == "date":
        return datetime.now().strftime("Today's Date : %d-%m-%Y")

    elif user_message in responses:
        return responses[user_message]

    else:
        return "Sorry! 😔 I don't understand that. Please try another question."