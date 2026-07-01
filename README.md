# Text-To-Speach
AI-powered text-to-audio conversion / AI-based text-to-speech

# Text-to-Speech Automation Script

**If anything is unclear or you have an issue, write to me — I will correct the description.**
## Introduction

This script automates the conversion of text blocks into high-quality MP3 audio files using Google Cloud's Text-to-Speech API with Chirp3 HD voices. It is designed for batch processing multiple text segments, making it ideal for creating audio versions of documentation, educational materials, reports, or any structured text content.

### How It Works

The script processes text through a simple pipeline:

1. **Input**: You provide text with multiple sections (called "tests") separated by line breaks
2. **Split**: The script identifies each test block using regex pattern matching
3. **Clean**: Each block is sanitized - markdown, emojis, and special characters are removed
4. **Convert**: The cleaned text is sent to Google Cloud TTS API
5. **Save**: Each test becomes a separate MP3 file with a sanitized filename
6. **Track**: Character usage is automatically counted and saved for quota monitoring

### How to Run

The script is designed to run with minimal configuration:

1. **Generate a Google Cloud API key** (see instructions below)
2. **Place your Google Cloud JSON key** in the same directory as the script
3. **Update the key filename** in the script if needed:
   ```python
   os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = 'your-key-file.json'
   ```
4. **Edit the `input_text` variable** with your content
5. **Run the script**:
   ```bash
   python tts_script.py
   ```

The script will automatically:
- Process all tests
- Generate MP3 files with descriptive names
- Track character usage in `char_count.txt`

---

## How to Generate Google Cloud API Keys

If you don't have Google Cloud credentials yet, follow these steps:

### Step 1: Create a Google Cloud Project

1. Go to the [Google Cloud Console](https://console.cloud.google.com/)
2. Click on the project dropdown at the top of the page
3. Click **"New Project"**
4. Enter a project name (e.g., "text-to-speech-project")
5. Click **"Create"**
6. Wait for the project to be created and select it

### Step 2: Enable the Text-to-Speech API

1. In the Google Cloud Console, navigate to **APIs & Services** > **Library**
2. Search for "Text-to-Speech API"
3. Click on the result
4. Click **"Enable"**

### Step 3: Set Up Billing

**Important:** The Text-to-Speech API requires billing enabled, but you get 1 million characters free per month.

1. Navigate to **Billing** in the Google Cloud Console
2. Click **"Link a billing account"**
3. Follow the prompts to set up billing (you'll need a credit card)
4. Don't worry - the free tier covers 1 million characters monthly

### Step 4: Create a Service Account and Download Key

1. Navigate to **IAM & Admin** > **Service Accounts**
2. Click **"Create Service Account"**
3. Fill in the details:
   - **Service account name**: `tts-service-account`
   - **Service account ID**: Auto-generated (or customize)
   - Click **"Create and Continue"**
4. Assign roles:
   - Search for and select **"Cloud Text-to-Speech API User"**
   - Click **"Continue"**
5. Click **"Done"** to finish creating the service account
6. Find your new service account in the list and click on it
7. Go to the **"Keys"** tab
8. Click **"Add Key"** > **"Create New Key"**
9. Select **JSON** as the key type
10. Click **"Create"** - the key file will download automatically
11. **Keep this file secure** and never share it publicly

### Step 5: Place the Key in Your Project

1. Move the downloaded JSON file to your script directory
2. Rename it to something simple (e.g., `key-google.json`)
3. Update the script with the correct filename:
   ```python
   os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = 'key-google.json'
   ```

### Step 6: Verify Your Setup

Run this quick test to verify your credentials work:

```python
from google.cloud import texttospeech

def test_credentials():
    try:
        client = texttospeech.TextToSpeechClient()
        print("Credentials are valid!")
        return True
    except Exception as e:
        print(f"Error: {e}")
        print("Please check your credentials and try again.")
        return False

test_credentials()
```

---

## Table of Contents
1. [Function Descriptions](#function-descriptions)
2. [Usage Examples](#usage-examples)
3. [Installation](#installation)
4. [Configuration](#configuration)
5. [Troubleshooting](#troubleshooting)

---

## FUNCTION DESCRIPTIONS

### 1. `sanitize_filename(text, max_length=232)`

**Purpose:**  
Cleans text to make it safe for use as a filename. Removes invalid characters that could cause filesystem errors on different operating systems.

**How it works:**
- Removes all characters except letters, numbers, spaces, and hyphens
- Replaces slashes (`/`) and ampersands (`&`) with spaces
- Truncates to 232 characters (safe limit for Windows/Linux)

**Example:**
```python
# Input
filename = "Project: Research & Development / Final Report 2024"

# Output
sanitize_filename(filename)
# Returns: "Project Research  Development  Final Report 2024"

# Explanation: 
# - ":" removed
# - "&" replaced with space
# - "/" replaced with space
# - Extra spaces preserved
```

**Real script example:**
```python
# Input: "Test 1: Introduction to Python & AI/ML"
# Output: "Test 1 Introduction to Python  AI ML"
# File: "Test 1 Introduction to Python  AI ML en-US-Chirp3-HD-Zephyr.mp3"
```

---

### 2. `split_tests(text)`

**Purpose:**  
Splits a large block of input text into individual test blocks for processing.

**How it works:**
- Uses regex to find lines that start without leading spaces
- Each such line marks the beginning of a new test
- Automatically strips extra whitespace around each block

**Example 1 - Basic structure:**
```python
input_text = '''
Test 1: Introduction
    First test content
    Second line

Test 2: Configuration
    Second test content
'''

result = split_tests(input_text)
# Result:
[
    'Test 1: Introduction\n    First test content\n    Second line',
    'Test 2: Configuration\n    Second test content'
]
```

**Example 2 - Complex structure:**
```python
input_text = '''
Chapter 1: Python Basics
    Python is a programming language.
    It is easy to learn.

Chapter 2: Data Structures
    Here we study data structures.
    Lists, dictionaries, tuples.
    
Chapter 3: Functions
    Learn to create functions.
'''

result = split_tests(input_text)
# Returns 3 separate tests
```

---

### 3. `clean_text_for_achernar(text)`

**Purpose:**  
Prepares raw text for the Text-to-Speech engine by removing elements that could cause errors or sound unnatural when spoken.

**What is removed/replaced:**
- `&` → `and` (sounds better in speech)
- Markdown: `**`, `#`, `` ` ``
- Emojis: Removes all emoji characters
- Special characters: `→`, `•`
- Apostrophes: `'`
- Double slashes: `//`
- Quotes: `"text"` → `text`

**Example 1 - Markdown and emojis:**
```python
text = """**Welcome** to the automation script! 
Today we are going to learn & practice Python.
Check this out: → 'Hello World' """

clean_text_for_achernar(text)
# Result:
"Welcome to the automation script! Today we are going to learn and practice Python. Check this out: Hello World"

# Explanation:
# - "**" removed
# - "" removed
# - "&" replaced with "and"
# - "→" removed
# - "'" removed
```

**Example 2 - Complex text:**
```python
text = """# Header
This is **important** text for reading.
Use //comments// for explanations.
Emojis: """  # With emojis

clean_text_for_achernar(text)
# Result:
"Header This is important text for reading. Use comments for explanations. Emojis: "

# Explanation:
# - "#" removed
# - "**" removed
# - "//" removed
# - All emojis removed
```

**Example 3 - Text with quotes:**
```python
text = """She said: "I love Python" 
and added: 'It is great!'"""

clean_text_for_achernar(text)
# Result:
"She said: I love Python and added: It is great!"

# Explanation: Quotes are removed, content inside preserved
```

---

### 4. `text_to_speech(plain_text, filename)`

**Purpose:**  
Main engine - converts cleaned text to an MP3 audio file using Google Cloud TTS.

**How it works:**
1. Initializes Google Cloud client
2. Randomly selects a voice from Chirp3 HD list
3. Configures audio parameters (quality, speed, pitch)
4. Sends text to the API
5. Saves received audio file

**Example 1 - Basic usage:**
```python
text = "Welcome to Python programming"
filename = "Introduction"

text_to_speech(text, filename)
# Creates: "Introduction en-US-Chirp3-HD-Zephyr.mp3"
# Audio: Natural reading of the text
```

**Example 2 - Long text:**
```python
text = """Python is a high-level programming language. 
It was created by Guido van Rossum and released in 1991.
Python emphasizes code readability with its notable use of significant whitespace."""

filename = "History of Python"

text_to_speech(text, filename)
# Creates a file with the entire text, spoken in one voice
# Duration: ~10-15 seconds (depends on length)
```

**Example 3 - Multiple runs with different voices:**
```python
# First run - random voice
text_to_speech("Hello world", "test1")
# May create: test1 en-US-Chirp3-HD-Puck.mp3

# Second run - different voice
text_to_speech("Hello world", "test2")
# May create: test2 en-US-Chirp3-HD-Leda.mp3

# Each time the voice is randomly selected
```

---

## USAGE EXAMPLES

### Example 1 - Technical Documentation

**Input text:**
```python
input_text = '''
API Documentation: Authentication
    To authenticate, you need an API key. 
    Include it in the header: `Authorization: Bearer YOUR_KEY`
    Example: GET /api/v1/users returns user list.

API Documentation: Error Handling
    Common errors: 400 (Bad Request), 401 (Unauthorized).
    Check the response body for details.
    Retry with exponential backoff if you get 429.
'''
```

**Processing:**
```python
for test in split_tests(input_text):
    first_sentence = test.split("\n")[0]  # "API Documentation: Authentication"
    plain_text = clean_text_for_achernar(test)
    text_to_speech(plain_text, first_sentence)
```

**Output:**
```
Saved: API Documentation Authentication en-US-Chirp3-HD-Zephyr.mp3
Test: 'API Documentation: Authentication' -> 98 characters

Saved: API Documentation Error Handling en-US-Chirp3-HD-Orus.mp3
Test: 'API Documentation: Error Handling' -> 87 characters
```

**Audio text:**
```
"API Documentation Authentication To authenticate you need an API key 
Include it in the header Authorization Bearer YOUR_KEY Example GET 
api v1 users returns user list"
```

---

### Example 2 - Educational Material

**Input text:**
```python
input_text = '''
Lesson 1: Variables in Python
    Variables store data. 
    Example: `name = "John"`, `age = 25`.
    Python is dynamically typed with no type declaration needed.

Lesson 2: Data Types
    Integers: `int` - whole numbers
    Floats: `float` - decimal numbers
    Strings: `str` - text data
    Booleans: `bool` - True/False
'''
```

**Output:**
```
Saved: Lesson 1 Variables in Python en-US-Chirp3-HD-Kore.mp3
Test: 'Lesson 1: Variables in Python' -> 156 characters

Saved: Lesson 2 Data Types en-US-Chirp3-HD-Fenrir.mp3
Test: 'Lesson 2: Data Types' -> 134 characters
```

**Audio text:**
```
"Lesson 1 Variables in Python Variables store data Example name equals John 
age equals 25 Python is dynamically typed no type declaration needed"
```

---

### Example 3 - Status Report

**Input text:**
```python
input_text = '''
Project Status: Week 1
    Sprint planning completed
    Backlog refined
    Development environment set up
    Code review in progress

Project Status: Week 2
    Feature A implemented
    Feature B being tested
    Deployment planned for Friday
    Critical bug fixed
'''
```

**Output:**
```
Saved: Project Status Week 1 en-US-Chirp3-HD-Achernar.mp3
Test: 'Project Status: Week 1' -> 112 characters

Saved: Project Status Week 2 en-US-Chirp3-HD-Sulafat.mp3
Test: 'Project Status: Week 2' -> 98 characters
```

**Audio text:**
```
"Project Status Week 1 Sprint planning completed Backlog refined 
Development environment set up Code review in progress"
```

---

### Example 4 - Long Historical Text

**Input text:**
```python
input_text = '''
History of Computers: Part 1
    The first computers were mechanical devices. 
    Charles Babbage designed the Analytical Engine in 1837.
    It used punch cards for input and could perform calculations.
    Ada Lovelace wrote the first algorithm for this machine.
    She is considered the first computer programmer.
    This was before electronic computers existed.

History of Computers: Part 2
    Electronic computers appeared in the 1940s.
    ENIAC was the first general-purpose electronic computer.
    It weighed 30 tons and occupied 1,800 square feet.
    The invention of the transistor in 1947 revolutionized computing.
    This led to smaller, faster, and more reliable machines.
'''
```

**Output:**
```
Saved: History of Computers Part 1 en-US-Chirp3-HD-Leda.mp3
Test: 'History of Computers: Part 1' -> 245 characters

Saved: History of Computers Part 2 en-US-Chirp3-HD-Charon.mp3
Test: 'History of Computers: Part 2' -> 198 characters
```

---

## INSTALLATION

### 1. Install Dependencies

```bash
# Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Install the library
pip install google-cloud-texttospeech
```

### 2. Create `requirements.txt`

```txt
google-cloud-texttospeech==2.17.0
```

Install via requirements:
```bash
pip install -r requirements.txt
```

### 3. Complete Test Script

```python
import os
import re
import random
from google.cloud import texttospeech

os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = 'key-google.json'

def test_workflow():
    """Test example of all functions working together"""
    
    # Sample input
    sample_text = '''
    Demo: Hello World
        This is a test of the text-to-speech system.
        It will convert this text to natural sounding speech.
        Enjoy the result!
    
    Demo: Numbers and Lists
        Let's count: one, two, three, four, five.
        Items in a list: apples, bananas, oranges.
        The system handles punctuation automatically.
    '''
    
    # Processing
    for test in split_tests(sample_text):
        title = test.split("\n")[0]
        cleaned = clean_text_for_achernar(test)
        print(f"\nOriginal title: {title}")
        print(f"Cleaned text: {cleaned[:100]}...")
        print(f"Character count: {len(cleaned)}")
        
        # Uncomment to generate audio
        # text_to_speech(cleaned, title)

if __name__ == "__main__":
    test_workflow()
```

---

## CONFIGURATION

### Voice Selection

The script randomly selects from these Chirp3 HD voices:

```python
voices = [
    "en-US-Chirp3-HD-Zephyr",   # Clear and professional
    "en-US-Chirp3-HD-Puck",     # Energetic and engaging
    "en-US-Chirp3-HD-Orus",     # Warm and natural
    "en-US-Chirp3-HD-Leda",     # Calm and soothing
    "en-US-Chirp3-HD-Kore",     # Bright and articulate
    "en-US-Chirp3-HD-Fenrir",   # Deep and authoritative
    "en-US-Chirp3-HD-Charon",   # Balanced and clear
    "en-US-Chirp3-HD-Aoede",    # Melodic and pleasant
    "en-US-Chirp3-HD-Achernar", # Crisp and modern
    "en-US-Chirp3-HD-Sulafat",  # Neutral and reliable
]
```

### Audio Parameters

```python
audio_config = {
    "audio_encoding": "MP3",
    "effects_profile_id": ["headphone-class-device"],
    "pitch": 0,              # Neutral pitch (-20 to 20)
    "speaking_rate": 1       # Normal speed (0.25 to 4.0)
}
```

### Custom Usage Examples

```python
# Change voice parameters
def text_to_speech_custom(plain_text, filename, rate=1.2, pitch=2.0):
    # Speed: 0.25-4.0
    # Pitch: -20 to 20
    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3,
        speaking_rate=rate,
        pitch=pitch
    )
    # ... rest of code similar
```

### Usage Check

```python
def check_usage():
    if os.path.exists(CHAR_COUNT_FILE):
        with open(CHAR_COUNT_FILE, "r") as f:
            used = int(f.read().strip())
            print(f"Characters used: {used}")
            print(f"Remaining this month: {1000000 - used}")
    else:
        print("Character count file not found")
```

---

## QUOTA AND LIMITS

Google Cloud Text-to-Speech quotas:
- Free tier: 1 million characters per month
- Standard: ~$16 per 1 million characters (Chirp3 HD)
- The script automatically tracks usage in `char_count.txt`

---

## TIPS

1. **Test with short texts first** to verify your configuration
2. **Monitor your quotas** by checking `char_count.txt` regularly
3. **Experiment with different voices** to find the best match for your content
4. **Keep your JSON key secure** - never commit it to version control
5. **Use SSML** for more natural speech (pauses, emphasis, prosody)

---

## TROUBLESHOOTING

| Error | Solution |
|-------|----------|
| `Could not load credentials` | Verify the JSON key file path exists and is correct |
| `Quota exceeded` | Check char_count.txt, reduce volume |
| `Invalid filename` | Automatically fixed by sanitize_filename() |
| `No audio generated` | Verify text is not empty after cleaning |
| `Permission denied` | Ensure your service account has "Cloud Text-to-Speech API User" role |
| `Billing not enabled` | Link a billing account to your Google Cloud project |

---

## LICENSE

This script is for educational purposes. Ensure compliance with:
- [Google Cloud Terms of Service](https://cloud.google.com/terms/)
- [Google Cloud Text-to-Speech Usage Limits](https://cloud.google.com/text-to-speech/quotas)

---

## SUPPORT

- **Google Cloud TTS Docs**: [Official Documentation](https://cloud.google.com/text-to-speech/docs)
- **Chirp3 HD Overview**: [Google Cloud Blog](https://cloud.google.com/blog/products/ai-machine-learning/google-cloud-text-to-speech-now-with-chirp3-hd-voices)
- **Google Cloud Console**: [https://console.cloud.google.com/](https://console.cloud.google.com/)

