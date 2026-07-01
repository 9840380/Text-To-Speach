import os
import re
import random
from google.cloud import texttospeech
# Path to the Google Cloud key
os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = 'key-google-ae4cb0f8a7b2.json'

# File to save the cumulative character count
CHAR_COUNT_FILE = "char_count.txt"

# === Functions ===

def sanitize_filename(text, max_length=232):
    """
    Purpose: Cleans the text to make it safe for use as a file name.
    How it works: Removes invalid symbols (special characters), replaces slashes/ampersands 
    with spaces, and cuts the length to prevent filesystem errors.
    """
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\/&]', ' ', text)
    return text[:max_length]

def split_tests(text):
    """
    Purpose: Splits a single large block of input text into individual tests.
    How it works: Uses a regular expression to look for lines that start without 
    leading spaces (new test indicators) and splits the text accordingly.
    """
    return [t.strip() for t in re.split(r'(?m)^(?=\S)', text) if t.strip()]

def clean_text_for_achernar(text):
    """
    Purpose: Prepares raw text for the Text-to-Speech engine.
    How it works: Strips out markdown syntax, emojis, arrows, and other special 
    characters that could cause errors or sound awkward when read by the AI voice.
    """
    text = text.replace("&", "and")
    text = text.replace("`", "")
    text = text.replace("◦", "•")
    text = text.replace("'", "")
    text = re.sub(r'\s+', ' ', text)
    text = text.translate(str.maketrans('', '', "→`🔹📨⚙️🛠🕵️🔑🗺🔁🔄📸📤💣"))
    text = re.sub(r"'(.*?)'", r"\1", text)
    text = text.replace("//", "")
    text = text.replace("•", "")
    text = text.replace("**", "")
    text = text.replace("#", "")
    return text.strip()

def text_to_speech(plain_text, filename):
    """
    Purpose: Converts processed text into an audio file (.mp3) using Google Cloud TTS.
    How it works: Initializes the API client, randomly picks one of the high-quality 
    Chirp3 HD voices, configures audio optimization for headphones, sends the text 
    to Google, and saves the received audio content to a file.
    """
    client = texttospeech.TextToSpeechClient()

    voice_name = random.choice([
        "en-US-Chirp3-HD-Zephyr", 
        "en-US-Chirp3-HD-Puck", 
        "en-US-Chirp3-HD-Orus", 
        "en-US-Chirp3-HD-Leda", 
        "en-US-Chirp3-HD-Kore", 
        "en-US-Chirp3-HD-Fenrir", 
        "en-US-Chirp3-HD-Charon", 
        "en-US-Chirp3-HD-Aoede", 
        "en-US-Chirp3-HD-Achernar", 
        # "en-US-Chirp3-HD-Erinome", 
        "en-US-Chirp3-HD-Sulafat", 
    ])
        # "en-US-Chirp3-HD-Gacrux", 
# Erinome is not very good for Ukr-Eng

    voice = texttospeech.VoiceSelectionParams(
        language_code="en-US",
        name=voice_name
    )

    audio_config = texttospeech.AudioConfig(
        audio_encoding=texttospeech.AudioEncoding.MP3,
        effects_profile_id=["headphone-class-device"],
        pitch=0,
        speaking_rate=1
    )

    synthesis_input = texttospeech.SynthesisInput(text=plain_text)
    response = client.synthesize_speech(
        input=synthesis_input,
        voice=voice,
        audio_config=audio_config
    )

    filename = f"{sanitize_filename(filename)} {voice_name}.mp3"
    with open(filename, "wb") as out:
        out.write(response.audio_content)
    print(f"✅ Saved: {filename}")

# === INPUT TEXT ===
input_text = '''
Test 1: Introduction to Python
    **Welcome** to the automation script! 🔹 
    Today we are going to learn how to clean text & convert it into speech. 
    It's going to be fun and simple. → Done.

Test 2: Google Cloud TTS Configuration
    This is the second test block. ⚙️
    We use the Chirp3-HD models to get high-quality audio outputs.
    Make sure your 'key-google.json' file is valid.

'''

# === Reading the cumulative character count ===
if os.path.exists(CHAR_COUNT_FILE):
    with open(CHAR_COUNT_FILE, "r") as f:
        try:
            total_chars = int(f.read().strip())
        except ValueError:
            total_chars = 0
else:
    total_chars = 0

# === Main processing loop ===
new_chars = 0

for test in split_tests(input_text):
    first_sentence = test.split("\n")[0]
    plain_text = clean_text_for_achernar(test)
    
    # Audio generation
    text_to_speech(plain_text, first_sentence)
    
    # Character counting
    char_count = len(plain_text)
    new_chars += char_count
    print(f"📄 Test: '{first_sentence}' → {char_count} characters")

# Updating the total character count
total_chars += new_chars
with open(CHAR_COUNT_FILE, "w") as f:
    f.write(str(total_chars))

print(f"\n📝 Characters used in this run: {new_chars}")
print(f"📝 Total characters used so far: {total_chars}")
