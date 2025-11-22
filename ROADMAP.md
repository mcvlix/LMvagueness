# LMVagueness Roadmap: Chrome Extension & UI Development

## Vision
Transform LMVagueness into a production-ready Chrome extension that helps users improve their prompts in real-time across any LLM interface (ChatGPT, Claude, Gemini, etc.).

---

## Phase 1: Chrome Extension Foundation

### Architecture Overview
```
extension/
├── manifest.json          # Extension configuration
├── background/            # Service worker for API calls
│   └── background.js
├── content/               # Injected into web pages
│   ├── content.js         # Detects LLM text areas
│   └── injector.js        # Injects UI components
├── popup/                 # Extension popup UI
│   ├── popup.html
│   ├── popup.js
│   └── popup.css
├── sidebar/               # Sidebar panel (optional)
│   ├── sidebar.html
│   ├── sidebar.js
│   └── sidebar.css
└── shared/
    ├── api.js             # Python backend API client
    └── utils.js           # Shared utilities
```

### Key Features to Implement

#### 1. **Real-time Prompt Analysis**
- Detect when user types in LLM text areas (ChatGPT, Claude, etc.)
- Show inline feedback as they type (with debouncing)
- Visual indicators: 🟢 Good, 🟡 Needs work, 🔴 Poor

#### 2. **Multiple Integration Points**
- **Inline overlay**: Floating widget on text areas
- **Popup panel**: Click extension icon for full analysis
- **Sidebar**: Persistent panel (Chrome sidebar API)
- **Context menu**: Right-click selected text → "Analyze prompt"

#### 3. **Backend API**
Since Chrome extensions can't run Python directly, you'll need:
- **Option A**: Web API (Flask/FastAPI) - Recommended for production
- **Option B**: Pyodide (Python in browser) - For client-side only
- **Option C**: Native messaging (Chrome ↔ Python script) - For local use

---

## Phase 2: UI/UX Design

### Design Principles
1. **Non-intrusive**: Don't block the user's workflow
2. **Actionable**: Show specific fixes, not just scores
3. **Visual**: Use color coding, icons, progress bars
4. **Fast**: Sub-second analysis (debounce typing)

### UI Components

#### Main Analysis Panel
```
┌─────────────────────────────────────┐
│  Prompt Analysis                    │
├─────────────────────────────────────┤
│  Overall Score: 72/100              │
│  ████████████░░░░░░░░ 72%           │
│                                     │
│  Risk: 🟡 Medium                    │
│  Coverage: 71% | Vagueness: 73      │
├─────────────────────────────────────┤
│  Fundamentals                       │
│  ✅ Persona (85%)                   │
│  ✅ Task (90%)                      │
│  ⚠️  Context (45%)                  │
│     ↳ Add background info...        │
│  ❌ Constraints (0%)                 │
│     ↳ Specify limits, deadlines...  │
│                                     │
│  Quick Fixes                        │
│  • Add constraints: Specify...     │
│  • Expand context: Add 1-2 para...  │
│                                     │
│  [Improve Prompt] [Dismiss]         │
└─────────────────────────────────────┘
```

#### Inline Badge (minimal)
```
[Prompt Quality: 72/100 🟡]
```

#### Color Scheme
- 🟢 Green: Score ≥ 75, Low risk
- 🟡 Yellow: Score 50-74, Medium risk  
- 🔴 Red: Score < 50, High risk

### UI Libraries to Consider
- **Vanilla JS**: Lightweight, no dependencies
- **React + Vite**: Modern, component-based (recommended)
- **Svelte**: Lightweight alternative
- **Tailwind CSS**: For styling

---

## 🔧 Phase 3: Technical Implementation

### 1. Backend API (FastAPI - Recommended)

Create `api/` directory:
```python
# api/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from prompt_agent import PromptAgent

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["chrome-extension://*"])

agent = PromptAgent()

class PromptRequest(BaseModel):
    prompt: str

@app.post("/analyze")
async def analyze_prompt(request: PromptRequest):
    report = agent.analyze(request.prompt)
    return {
        "score": report.vagueness.score,
        "coverage": report.coverage,
        "risk_level": report.risk_level,
        "fundamentals": [
            {
                "name": f.name,
                "met": f.met,
                "score": f.score,
                "recommendation": f.recommendation
            }
            for f in report.fundamentals
        ],
        "quick_actions": report.quick_actions,
        "vague_terms": report.vagueness.vague_terms
    }
```

### 2. Chrome Extension Manifest (v3)

```json
{
  "manifest_version": 3,
  "name": "LMVagueness - Prompt Analyzer",
  "version": "1.0.0",
  "description": "Analyze and improve your LLM prompts before sending",
  "permissions": [
    "activeTab",
    "storage",
    "sidePanel"
  ],
  "host_permissions": [
    "https://chat.openai.com/*",
    "https://claude.ai/*",
    "https://bard.google.com/*"
  ],
  "background": {
    "service_worker": "background/background.js"
  },
  "content_scripts": [
    {
      "matches": ["<all_urls>"],
      "js": ["content/content.js"],
      "css": ["content/content.css"]
    }
  ],
  "action": {
    "default_popup": "popup/popup.html",
    "default_icon": {
      "16": "icons/icon16.png",
      "48": "icons/icon48.png",
      "128": "icons/icon128.png"
    }
  },
  "side_panel": {
    "default_path": "sidebar/sidebar.html"
  },
  "icons": {
    "16": "icons/icon16.png",
    "48": "icons/icon48.png",
    "128": "icons/icon128.png"
  }
}
```

### 3. Content Script Detection

Detect LLM text areas:
```javascript
// content/content.js
const LLM_SELECTORS = {
  chatgpt: 'textarea[placeholder*="Message"]',
  claude: 'div[contenteditable="true"]',
  bard: 'textarea[placeholder*="Enter a prompt"]'
};

function detectLLMInterface() {
  // Detect which LLM site we're on
  // Return selector for text input
}

function injectAnalysisUI() {
  // Create floating widget
  // Listen to input events
  // Call API and update UI
}
```

---

## ✨ Phase 4: Enhanced Features

### 1. **Prompt History & Trends**
- Store analyzed prompts locally (Chrome storage)
- Show improvement over time
- Export history as CSV/JSON

### 2. **Smart Suggestions**
- Auto-complete improvements
- "One-click fix" buttons
- Template library (common prompt patterns)

### 3. **Comparison Mode**
- Compare two prompt versions side-by-side
- Show diff of improvements

### 4. **Custom Rules**
- Let users add custom vague terms
- Custom fundamental checks
- Industry-specific templates

### 5. **Integration Features**
- Export to Notion, Obsidian, etc.
- Share analysis via link
- Team workspace (if you add auth)

### 6. **Psychogenic Detection** (from your roadmap)
- Detect DCS/HES/SIS patterns
- Flag potentially harmful prompts
- Reference: https://arxiv.org/abs/2509.10970

---

##  Phase 5: Production Readiness

### Development Setup
1. **Local Development**
   ```bash
   # Backend
   cd api && uvicorn main:app --reload
   
   # Extension
   # Load unpacked extension in Chrome
   ```

2. **Testing**
   - Unit tests for analysis logic
   - E2E tests with Playwright/Puppeteer
   - Test on multiple LLM sites

3. **Build Process**
   - Webpack/Vite for bundling
   - TypeScript (optional but recommended)
   - Minification for production

### Deployment Options

#### Backend
- **Railway**: Easy Python deployment
- **Render**: Free tier available
- **Fly.io**: Good for Python apps
- **AWS Lambda**: Serverless option

#### Extension
- **Chrome Web Store**: Main distribution
- **Firefox Add-ons**: Port to Firefox
- **Edge Add-ons**: Port to Edge

### Documentation
- User guide (screenshots, GIFs)
- Developer docs (API, contribution guide)
- Video demo/tutorial

---

##  Phase 6: Professional Touches

### For Your Portfolio/Resume

1. **GitHub Setup**
   -  Good README (you have this!)
   -  LICENSE file (MIT recommended)
   -  CONTRIBUTING.md
   -  Issue templates
   -  GitHub Actions (CI/CD)

2. **Project Showcase**
   - Live demo link
   - Architecture diagram
   - Blog post about the problem/solution
   - Case studies (before/after prompts)

3. **Metrics to Track**
   - Extension installs
   - Prompts analyzed
   - Average score improvements
   - User feedback

4. **Open Source**
   - Make it open source (if comfortable)
   - Accept contributions
   - Build community

---

## 🛠️ Quick Start: Extension Skeleton

I can help you create:
1. Basic Chrome extension structure
2. FastAPI backend
3. React-based popup UI
4. Content script for detection

Would you like me to scaffold these now?

---

##  Priority Checklist

### MVP (Minimum Viable Product)
- [ ] Chrome extension loads
- [ ] Detects text in ChatGPT/Claude
- [ ] Calls Python backend API
- [ ] Shows basic score + recommendations
- [ ] Works on 2+ LLM sites

### V1.0 (Launch Ready)
- [ ] Beautiful UI with animations
- [ ] Real-time analysis (debounced)
- [ ] Prompt history
- [ ] Export functionality
- [ ] Chrome Web Store listing
- [ ] Documentation

### V2.0 (Growth)
- [ ] Psychogenic detection
- [ ] Custom rules
- [ ] Team features
- [ ] Mobile app (optional)
- [ ] Browser extension for Firefox/Edge

---

##  Additional Ideas

1. **AI-Powered Suggestions**: Use GPT-4 to generate improved prompt versions
2. **Prompt Marketplace**: Share high-quality prompts
3. **A/B Testing**: Test prompt variations
4. **Analytics Dashboard**: Track prompt quality trends
5. **Integration with Prompt Engineering Tools**: LangChain, Promptify, etc.

---

##  Next Steps

1. **Decide on architecture**: API vs Pyodide vs Native messaging
2. **Choose UI framework**: React, Svelte, or Vanilla JS
3. **Set up development environment**
4. **Build MVP in 1-2 weeks**
5. **Get beta testers**
6. **Launch on Chrome Web Store**

---

##  Resources

- [Chrome Extension Docs](https://developer.chrome.com/docs/extensions/)
- [Manifest V3 Migration](https://developer.chrome.com/docs/extensions/mv3/intro/)
- [FastAPI Tutorial](https://fastapi.tiangolo.com/)
- [React + Chrome Extension](https://github.com/jongha/react-extension-boilerplate)

---

**Questions?** Let me know what you'd like to tackle first! I can help scaffold the extension structure, set up the API, or build the UI components.

