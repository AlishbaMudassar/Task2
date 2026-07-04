# 🕌 Ayesha Hall Assistant
### Hostel Support Chatbot — UET Taxila

> A beautiful, intelligent hostel assistant for **Ayesha Hall, University of Engineering & Technology Taxila**. Built with Python + Streamlit. Zero ML training, zero API keys, runs instantly.

---

## ✨ What It Does

The Ayesha Hall Assistant is a **rule-based NLP chatbot** that handles common hostel queries 24/7 — so students don't have to wait for office hours to get basic information.

| What you can ask | Example |
|---|---|
| 🍽️ Mess timings & menu | *"what time is breakfast"* |
| 📝 Leave application | *"I want to apply for leave"* |
| ✅ Leave status | *"is my leave approved"* |
| 🔧 Room complaints | *"my fan is not working"* |
| 🏢 Warden contact | *"how do I contact the warden"* |
| 🧺 Laundry info | *"where can I do laundry"* |
| 📶 Wi-Fi issues | *"wifi not working"* |
| 💳 Hostel fee | *"when is hostel fee due"* |
| 🚪 Gate timings | *"what time does the gate close"* |
| 👪 Visitor policy | *"can my family visit"* |
| 🆘 Human escalation | *"I want to talk to the warden"* |

---

## 🖥️ Screenshots

```
┌─────────────────────────────────────────────────────────────────┐
│  Sidebar               │  Hero Banner (maroon gradient)          │
│  ─────────────────     │  ┌──────────────────────────────────┐  │
│  🕌 Ayesha Hall        │  │ 🎓 UET Taxila · Hostel Services  │  │
│  UET TAXILA            │  │                                  │  │
│                        │  │  Ayesha Hall Assistant           │  │
│  Room 204  [Paid]      │  │  Your 24/7 hostel helpdesk       │  │
│  Room 310  [Paid]      │  │                                  │  │
│  Room 118  [Paid]      │  │  [Mess] [Leave] [Room] [Warden]  │  │
│  Room 402  [Unpaid]    │  └──────────────────────────────────┘  │
│  Room 225  [Paid]      │                                         │
│                        │  🕌  Walaikum Assalam! I can help       │
│  Conversation state    │      with mess timings, leave...        │
│  active_intent: —      │                                         │
│  pending_slots: —      │  🧕  I want to apply for leave          │
│  turn_count:  3        │       intent: apply_leave · 100%        │
│                        │                                         │
│                        │  🕌  Could you share your room number?  │
│                        │                                         │
│                        │  🧕  204                                │
│                        │                                         │
│                        │  🕌  ✅ Leave application started...    │
│                        │  ─────────────────────────────────────  │
│                        │  [ Type your message...            ] ➤  │
└─────────────────────────────────────────────────────────────────┘
```

**Design palette:** Deep maroon `#7B2D2D` · Warm cream `#FBF6EE` · Terracotta `#C96B42`  
**Fonts:** Playfair Display (headings) · Inter (body)

---

## 🚀 Installation & Running

### Prerequisites
- Python 3.9 or higher
- pip
- (Recommended) a conda or venv environment

### Step 1 — Extract the project
```bash
cd ~/Downloads
unzip Ayesha_Hall_Assistant.zip
cd Ayesha_Hall_Assistant
```

### Step 2 — Create a virtual environment (recommended)
```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```
> **Only one dependency:** `streamlit`. The entire chatbot logic uses Python's standard library only.

### Step 4 — Run the app
```bash
streamlit run app.py
```
A browser tab will open automatically at `http://localhost:8501`

---

## 💻 Alternative: Terminal Mode (no install needed)

If you just want to test the chatbot logic without Streamlit:
```bash
python3 cli.py
```

Available commands inside the CLI:

| Command | Action |
|---|---|
| `/debug` | Show current conversation state |
| `/reset` | Start a new conversation |
| `/rooms` | List sample room numbers |
| `exit` | Quit |

---

## 🧠 How It Works

### Intent Recognition
Every message goes through a **3-pass rule-based classifier** (`nlp_engine.py`):

```
Pass 1 — Regex matching    → confidence 1.0   (exact pattern match)
Pass 2 — Keyword overlap   → confidence 0.4–0.7 (fuzzy fallback)
Pass 3 — Fallback intent   → confidence 0.0   (nothing matched)
```

No ML training. No API calls. Fully deterministic and explainable.

### Multi-Turn Context Tracking
The `DialogueManager` remembers conversation state across turns:

```
Student: "I want to apply for leave"
   ↓  Bot asks for room number
   ↓  State: active_intent=apply_leave, pending_slots=[room_number]

Student: "it's room 204"
   ↓  Bot extracts room number from noisy text
   ↓  State: pending_slots cleared → intent RESOLVED
   ↓  Bot queries mock backend → gives real answer for Room 204
```

The sidebar's live **Conversation State** panel shows this happening in real time.

### Architecture
```
intents.py           ← intent catalog (patterns, keywords, responses)
    ↓
nlp_engine.py        ← regex classifier + entity extraction
    ↓
dialogue_manager.py  ← multi-turn state machine + slot filling
    ↓
mock_backend.py      ← simulated hostel records (rooms, leave, fees)
    ↓
app.py (Streamlit)   ← beautiful web UI
cli.py (terminal)    ← lightweight testing interface
```

---

## 🧪 Sample Data — Room Numbers to Try

| Room | Fee Status | Leave Status | Notes |
|---|---|---|---|
| `204` | ✅ Paid | ✅ Approved | All clear |
| `310` | ✅ Paid | ⏳ Pending | Awaiting warden approval |
| `118` | ✅ Paid | — | ⚠️ Open complaint: fan |
| `402` | ❌ Unpaid | — | Fee overdue |
| `225` | ✅ Paid | — | No issues |

Any other room number → graceful "not found" response.

---

## 🗂️ Project Structure

```
Ayesha_Hall_Assistant/
│
├── app.py                    ← Streamlit web UI (run this)
├── cli.py                    ← Terminal chat interface
│
├── intents.py                ← 14 hostel intents with regex patterns
├── nlp_engine.py             ← Rule-based classifier + entity extractor
├── dialogue_manager.py       ← Multi-turn context tracking & slot filling
├── mock_backend.py           ← Simulated room/leave/fee records
│
├── requirements.txt          ← streamlit (only dependency)
├── README.md                 ← This file
│
└── tests/
    ├── test_nlp_engine.py    ← 17 NLU unit tests
    └── test_dialogue_manager.py  ← 17 dialogue unit tests
```

---

## ✅ Running the Tests

```bash
python3 -m unittest discover -s tests -v
```

Expected output:
```
Ran 34 tests in 0.008s
OK
```

All 34 tests cover: intent classification, entity extraction, slot filling, topic switching, edge cases, and conversation history.

---

## 🔧 Adding New Intents

Adding a new hostel topic requires editing **only `intents.py`** — no other file changes needed:

```python
"new_intent": {
    "patterns": [
        r"\byour regex pattern here\b",
    ],
    "keywords": ["keyword1", "keyword2"],
    "responses": [
        "Your bot reply here.",
    ],
    "priority": 6,
},
```

---

## 🌐 Extending for Production

| Upgrade | How |
|---|---|
| Real hostel database | Replace functions in `mock_backend.py` with actual API/DB calls |
| WhatsApp integration | Swap `app.py` for a Twilio webhook — `dialogue_manager.py` stays the same |
| ML classifier | Replace `IntentClassifier.classify()` internals with an sklearn model |
| LLM fallback | Call an LLM API only when intent = `fallback` for open-ended queries |
| Multi-language (Urdu) | Add Urdu regex patterns to `intents.py` alongside existing English ones |

---

## 👩‍💻 Built With

- **Python 3.9+** — standard library for all core logic
- **Streamlit** — web UI framework
- **Regex (re module)** — intent pattern matching
- **Dataclasses** — clean state management
- **unittest** — test suite

---

*Ayesha Hall Assistant · UET Taxila · Rule-based NLP · Multi-turn context tracking*
