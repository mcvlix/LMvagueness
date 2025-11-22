# Quick Start: Building the Chrome Extension

## Step 1: Set Up Backend API

### Install Dependencies
```bash
pip install fastapi uvicorn python-multipart
```

### Create API Directory
```bash
mkdir -p api
cd api
```

### Create `api/main.py` (I'll create this for you)
### Create `api/requirements.txt`
```txt
fastapi>=0.104.0
uvicorn[standard]>=0.24.0
python-multipart>=0.0.6
```

### Run Backend
```bash
cd api
uvicorn main:app --reload --port 8000
```

## Step 2: Create Chrome Extension

### Directory Structure
```
extension/
├── manifest.json
├── background/
│   └── background.js
├── content/
│   ├── content.js
│   └── content.css
├── popup/
│   ├── popup.html
│   ├── popup.js
│   └── popup.css
└── icons/
    ├── icon16.png
    ├── icon48.png
    └── icon128.png
```

### Load Extension in Chrome
1. Open Chrome → `chrome://extensions/`
2. Enable "Developer mode"
3. Click "Load unpacked"
4. Select the `extension/` folder

## Step 3: Test It

1. Open ChatGPT or Claude
2. Type a prompt
3. Click the extension icon
4. See the analysis!

---

**Next**: I can create all these files for you. Just say "create the extension files" and I'll scaffold everything!

