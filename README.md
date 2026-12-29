# Telegram Password Generator Bot

A Telegram bot built with Python and `pyTelegramBotAPI` for generating cryptographically secure passwords of custom length.

<p align="center">
  <img src="preview.png" alt="Telegram Password Generator Bot preview" width="750">
  <br>
  <em>Bot preview in Telegram</em>
</p>

## About the Project

Hi, I am Tim. I am 15 years old and I have been learning Python since November 11, 2026. I started building this bot on December 9, 2026, and completed the first public version in 20 days.

This is my first Telegram bot project. My goal was to practice handling user input, inline buttons, error protection, environment variables, and publishing a clean repository to GitHub.

## Features

- **Cryptographically Secure Generation:** Uses Python's built-in `secrets` module together with letters, digits, and punctuation (`string.ascii_letters`, `string.digits`, `string.punctuation`).
- **Custom Length:** Supports passwords from 1 to 256 characters.
- **One-Tap Copy:** Passwords are formatted inside `<code>` tags so users can copy them with a single tap.
- **Inline Controls:** Every generated password includes buttons to regenerate with the same length, choose a new length, or delete the password message.
- **Input Validation:** Handles invalid inputs (non-numeric values, out-of-range numbers, stickers/media, and command interruptions) without crashing.
- **Built-in Feedback System:** Users can send text feedback (up to 2000 characters) directly to the bot administrator.

## Commands

- `/start` - Start the bot and view the welcome message.
- `/help` - View available commands and features.
- `/genpass` - Generate a new password.
- `/feedback` - Send text feedback to the developer.
- `/cancel` - Cancel the current password generation or feedback input.

## Security Note

This project was created for learning purposes. Because Telegram stores messages in chat history, generating real passwords inside a messenger is less secure than using a dedicated local password manager. If you use a generated password, delete the message immediately using the **Delete password** button (Telegram allows bots to delete messages within 48 hours).

## Tech Stack

- Python 3
- [pyTelegramBotAPI](https://github.com/eternnoir/pyTelegramBotAPI) (`telebot`)
- [python-dotenv](https://github.com/theskumar/python-dotenv)
- Python Standard Library (`secrets`, `string`, `html`, `os`)

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Create a `.env` file in the project root with your credentials:
   ```env
   TOKEN=your_bot_token
   MY_ID=your_telegram_id
   ```
3. Run the bot:
   ```bash
   python password_generator_bot.py
   ```