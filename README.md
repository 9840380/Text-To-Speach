# Text-to-Speech Script

Turns blocks of text into MP3 audio files using Google's Text-to-Speech API. Good for turning notes, docs, or lessons into audio you can listen to.

## What it does

You write some text (split into sections), run the script, and it saves each section as its own MP3 file, read aloud by a natural-sounding AI voice.

## Before you start

You need a free Google Cloud account and an API key file. Here's how to get one:

1. Go to [console.cloud.google.com](https://console.cloud.google.com/) and create a new project.
2. Search for **"Text-to-Speech API"** in the API Library and click **Enable**.
3. Go to **Billing** and link a card. This sounds scary, but Google gives you **1 million free characters per month** — more than enough for personal use. You won't be charged unless you go far over that.
4. Go to **IAM & Admin → Service Accounts → Create Service Account**.
   - Give it a role called **"Cloud Text-to-Speech API User"**.
5. Open the new service account → **Keys** tab → **Add Key → Create New Key → JSON**.
   - This downloads a `.json` file. This is your password — keep it private.
6. Put that `.json` file in the same folder as the script.
7. Open the script and change this line to match your file's name:
   ```python
   os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = 'your-key-file.json'
   ```

## How to use it

1. Install the one thing you need:
   ```bash
   pip install google-cloud-texttospeech
   ```

2. Open the script and edit the `input_text` block near the bottom with your own content. Each section needs a title on its own line, with the details indented underneath, like this:
   ```
   Chapter 1: Getting Started
       This is the text that will be read aloud.
       You can write as many lines as you want here.

   Chapter 2: Next Steps
       This becomes a second, separate audio file.
   ```

3. Run it:
   ```bash
   python Text-to-speech-Google.py
   ```

4. Done. You'll get one MP3 file per section, named after its title, saved in the same folder.

## What happens automatically

- **Text gets cleaned up** — things like `**bold**`, `#`, emojis, and stray symbols are stripped out so the voice doesn't try to read them aloud.
- **A random voice is picked** for each file from a list of 10 good-quality voices, so your files won't all sound identical.
- **Character usage is tracked** in a file called `char_count.txt`, so you can keep an eye on how close you are to that 1-million-character free limit.

## Common problems

| Problem | What to do |
|---|---|
| "Could not load credentials" | Double check the `.json` file is in the folder and the filename in the script matches exactly. |
| "Permission denied" | Make sure your service account has the "Cloud Text-to-Speech API User" role. |
| "Billing not enabled" | You need to link a billing account, even though it's free under 1M characters. |
| Nothing gets saved | Make sure your text isn't empty after the titles/sections. |

## A note on cost

Free up to 1,000,000 characters a month. After that, roughly $16 per extra million characters. For personal use (a few chapters or documents a month), you're very unlikely to ever pay anything.

---

If something doesn't work or isn't clear, feel free to reach out and I'll fix the instructions.
