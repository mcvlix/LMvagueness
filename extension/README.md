# LMVagueness Chrome Extension - 3 Files Total!

## Quick Start (2 minutes)

### Step 1: Start the Backend

**Option A - Use the script:**
```bash
./start.sh
```

**Option B - Manual:**
```bash
cd api
pip3 install -r requirements.txt
python3 -m uvicorn main:app --reload
```

You should see: `Uvicorn running on http://127.0.0.1:8000`

### Step 2: Load Extension in Chrome

1. Open Chrome
2. Go to `chrome://extensions/` (paste in address bar)
3. **Enable "Developer mode"** (toggle in top-right)
4. Click **"Load unpacked"**
5. Navigate to and select the `extension/` folder
6. You should see "LMVagueness" appear in your extensions list

### Step 3: Test It!

1. Click the **LMVagueness icon** in your Chrome toolbar (puzzle piece icon)
2. Paste a prompt like: "Help me with something"
3. Click **"Analyze"**
4. See the results!

### Troubleshooting

- **"Error: Failed to fetch"** → Make sure backend is running (Step 1)
- **Extension not showing** → Check `chrome://extensions/` for errors (red text)
- **Can't load extension** → Make sure you selected the `extension/` folder, not the parent folder

## Files
- `manifest.json` - Extension config
- `popup.html` - Everything (HTML + CSS + JS in one file)
- `background.js` - Minimal service worker

That's it! 

