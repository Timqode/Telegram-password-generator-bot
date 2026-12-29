# Password Generator

import telebot
import secrets
import string
from telebot import types 
import html
import os 
from dotenv import load_dotenv
load_dotenv()
token = os.getenv("TOKEN")
my_id = int(os.getenv("MY_ID"))

bot = telebot.TeleBot(token)

bot_start = """Welcome!

This bot helps you generate strong and secure cryptographic passwords for any purpose.

To learn more about the bot's features and available commands, use /help.

Enjoy using the bot!"""

bot_help = """Main commands and features of this bot:

<b>Start</b>
/start - Start the bot.

<b>Help</b>
/help - View the bot's features and available commands.

<b>Password Generation</b>
The main purpose of this bot is to generate strong, secure cryptographic passwords that you can use to protect your accounts and personal data.
/genpass - Generate a secure password.

<b>Feedback</b>
After testing and using the bot, you can leave feedback about your experience. Your feedback is very important to me and helps me improve the bot. I would really appreciate it!
/feedback - Leave feedback."""

bot_password_length = """Great! What password length would you like?
Please enter a number between 1 and 256 using digits only.
<blockquote>For example: 16</blockquote>
If you want to cancel, use the /cancel command."""

bot_generated_password1 = """Success! Your generated password:"""

bot_generated_password2 = """<b>Warning!</b> 
If you decide to use this password, delete it from the bot for security reasons.
If you're not satisfied with this password, you can generate a new one!"""

bot_feedback = """Great! Your feedback must contain text only (Telegram emojis are also supported). Other content types (photos, audio, and videos) are not supported. <b>Maximum feedback length:</b> 2000 characters.
If you want to cancel, use the /cancel command."""

bot_error_generation = """Invalid input! Please enter the password length using digits only, as shown in the example above.
<b>Minimum length:</b> 1
<b>Maximum length:</b> 256
<blockquote>For example: 16</blockquote>
If you want to cancel, use the /cancel command."""

bot_error_feedback = """Invalid input! Feedback can only be submitted as text.
If you want to cancel, use the /cancel command."""

bot_error_feedbackbig = """Invalid input! Your feedback exceeds the maximum length of 2000 characters.
If you want to cancel, use the /cancel command."""

all_symbols = string.ascii_letters + string.digits + string.punctuation

# Start
@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(message.chat.id, bot_start)

# Help
@bot.message_handler(commands=["help"])
def help_command(message):
    bot.send_message(message.chat.id, bot_help, parse_mode="HTML")

# Password generation
@bot.message_handler(commands=["genpass"])
def ask_password_length(message):
        length_prompt = bot.send_message(message.chat.id, bot_password_length, parse_mode="HTML")
        bot.register_next_step_handler(length_prompt, generate_password)
def generate_password(message):
    if message.text == "/cancel":
        bot.send_message(message.chat.id, "OK! Password generation has been cancelled.")
        return
    if message.text == "/start":
        start(message)
        return
    if message.text == "/genpass":
        ask_password_length(message)
        return
    if message.text == "/feedback":
        ask_feedback(message)
        return
    if message.text == "/help":
         help_command(message)
         return
    try:
        length = int(message.text)
        if length == 0 or length < 0:
            msg = bot.send_message(message.chat.id, bot_error_generation, parse_mode="HTML")
            bot.register_next_step_handler(msg, generate_password)
        elif length > 256:
            msg = bot.send_message(message.chat.id, bot_error_generation, parse_mode="HTML")
            bot.register_next_step_handler(msg, generate_password)
        else:
            password = ''.join((secrets.choice(all_symbols)) for _ in range(int(message.text)))
            markup = types.InlineKeyboardMarkup()
            button1 = types.InlineKeyboardButton("Same length", callback_data=f"editpass1:{length}")
            button2 = types.InlineKeyboardButton("New length", callback_data="editpass")
            button3 = types.InlineKeyboardButton("Delete password", callback_data="delete")
            markup.row(button1, button2)
            markup.row(button3)
            bot.send_message(message.chat.id, bot_generated_password1 + 
                        f"\n<blockquote><code>{html.escape(password)}</code></blockquote>\n" + bot_generated_password2, parse_mode="HTML", reply_markup=markup)
    except(ValueError, TypeError):
            msg = bot.send_message(message.chat.id, bot_error_generation, parse_mode="HTML")
            bot.register_next_step_handler(msg, generate_password)

# Buttons
@bot.callback_query_handler(func=lambda callback: True)
def callback_message(callback):
    try:
        if callback.data == "delete":
            bot.delete_message(callback.message.chat.id, callback.message.message_id)
            bot.answer_callback_query(callback.id, "Password deleted!", show_alert=True)
    except(telebot.apihelper.ApiTelegramException):
         bot.answer_callback_query(callback.id, "More than 48 hours have passed since the message was sent. The password can no longer be deleted!", show_alert=True)
    if callback.data == "editpass":
        bot.answer_callback_query(callback.id)
        length_prompt1 = bot.send_message(callback.message.chat.id, bot_password_length, parse_mode="HTML")
        bot.register_next_step_handler(length_prompt1, generate_password)
    if callback.data.startswith("editpass1:"):
        parts = callback.data.split(":")
        number = int(parts[1])
        bot.answer_callback_query(callback.id)
        password = ''.join((secrets.choice(all_symbols)) for _ in range(number)) 
        bot.send_message(callback.message.chat.id, bot_generated_password1 + f"\n<blockquote><code>{html.escape(password)}</code></blockquote>\n" + bot_generated_password2, parse_mode="HTML", reply_markup=callback.message.reply_markup)

# Feedback
@bot.message_handler(commands=["feedback"])
def ask_feedback(message):
    feedback_bot = bot.send_message(message.chat.id, bot_feedback, parse_mode="HTML")
    bot.register_next_step_handler(feedback_bot, send_feedback)
def send_feedback(message):
    if message.text == "/cancel":
            bot.send_message(message.chat.id, "OK! Feedback submission has been cancelled.")
            return
    if message.text == "/start":
        start(message)
        return
    if message.text == "/genpass":
        ask_password_length(message)
        return
    if message.text == "/feedback":
        ask_feedback(message)
        return
    if message.text == "/help":
        help_command(message)
        return
    if message.content_type != "text":
        iftypenottext = bot.send_message(message.chat.id, bot_error_feedback)
        bot.register_next_step_handler(iftypenottext, send_feedback)
        return
    if len(message.text) > 2000:
        iffeedbackbig = bot.send_message(message.chat.id, bot_error_feedbackbig)
        bot.register_next_step_handler(iffeedbackbig, send_feedback)
        return
    bot.send_message(my_id, f'''New feedback received!

<b>User information:</b>
────────────────────────
<b>First name:</b> <blockquote>{html.escape(message.from_user.first_name or "Unknown")}</blockquote>
<b>Last name:</b> <blockquote>{html.escape(message.from_user.last_name or "Unknown")}</blockquote>
<b>Username:</b> <blockquote>{message.from_user.username or "Unknown"}</blockquote>
<b>Language:</b> <blockquote>{message.from_user.language_code or "Unknown"}</blockquote>
────────────────────────
<b>Feedback:</b> <blockquote expandable>{html.escape(message.text)}</blockquote>''', parse_mode="HTML")
    bot.send_message(message.chat.id, "Success! Thank you for your feedback. It means a lot to me!")

bot.infinity_polling()
