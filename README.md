# Nashik Local Guide 🇮🇳

A simple AI assistant built with **Kiro** that understands Nashik’s local culture, slang, and geography.

## Problem
Generic AI does not understand local nuances. Residents or visitors in Nashik often need:
- Food recommendations
- Street-level navigation tips
- Guidance using local slang and culture

## Solution
**Nashik Local Guide** leverages **Kiro** with a custom context file (`.kiro/product.md`) to:
- Remember multi-turn conversations
- Provide Nashik-specific answers
- Reflect local slang, culture, and food preferences


## How it Works
1. `.kiro/product.md` encodes Nashik local knowledge:
   - Famous foods (misal, poha, vada pav)
   - Popular streets, neighborhoods, and landmarks
   - Common slang and phrases
2. AI responses are **localized and culturally relevant**, maintaining memory across multiple turns

---

## Screenshots / Demos

###  Kiro Steering Context
- `.kiro/product.md` contains Nashik-specific cultural rules
- Language style (Marathi / Hindi / English)
- Food, temple, and timing preferences
- Local conversational tone (“Nashik bhau”)

 Screenshot shows:
- Kiro IDE open
- `product.md` loaded as steering context
- Kiro using this context while assisting development

---

###  Code Generation with Kiro
- Kiro helped generate and refine the CLI logic
- Conversational flow was shaped using local rules
- Responses were adjusted to avoid generic or tourist-style answers

 Screenshot shows:
- Kiro suggesting or refining `main.py`
- Nashik-style responses being shaped

---

## How to Run Locally

##  How to Run
1. Clone the repository:
```bash
git clone <your-repo-link>
cd nashik-local-guide
Run the CLI application:

bash
Copy code
python main.py
Follow prompts in the terminal.

Type exit or quit to end the sessio

## Folder structure
nashik-local-guide/
│
├── app.py
├── requirements.txt
├── README.md
├── screenshots/
│   ├── code-generation.png
│   ├── kiro-IDE.png
│   └── terminal-demo.png
└── .kiro/
    └── product.md


.kiro/product.md contains all local context and knowledge

###  Features

Context-aware local recommendations

Short, friendly responses

Respects religious and cultural sentiments

Marathi/Hindi/English conversational switching