# Medical AI testing tools

A Python project for testing AI integration across various tasks in the medical sector, including image recognition, audio analysis, medication identification, and other healthcare applications.

## Prerequisites

This project requires a Gemini API key to function properly. You need to:

1. Obtain a Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Set the environment variable `GEMINI_API_KEY` with your API key:
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   ```

## Setup

1. Clone or navigate to the project directory
2. Activate the virtual environment:
   ```bash
   source venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the main application:
```bash
python main.py
```

## Development

To deactivate the virtual environment:
```bash
deactivate
```
