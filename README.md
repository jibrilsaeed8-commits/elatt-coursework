# ELATT Coursework — Jibril Saeed

My coding and coursework portfolio from ELATT (Level 3 AI & Software Development), 2026.

## Projects

| Folder | What it is |
|---|---|
| `CreatorOS_Lite_Gemini_Ready/` | **CreatorOS Lite** — Python desktop content-creation assistant with Google Gemini integration (AI unit assignment, June 2026). |
| `Vision AI/` | **VisionGuard** — webcam motion / face / object detection suite, with tests and a student reflection. |
| `NLP_code_subject/` | NLP interview-practice assistant (question engine, scoring, analytics). Working version in `CODE/`, finished version in `completed_build/`. |
| `Unit 635/` | Unit 635 — tasks 5, 7 and 8, each with code and evidence documents. |
| `Software_Development_Work/` | Units 044 & 892 (Tokyo and York tourism websites plus Task A), Unit 644 tasks 2–7, and Level 3 work including the Mini Pharmacy Stock Management System. |
| `EPQwork/` | Extended Project Qualification — graphene-in-computing dissertation (drafts and final submission), diagrams, presentation and research notes. |
| `Blackjack/` | Blackjack card game written in Processing (Python mode). |
| `Customer Service/` | ICT customer-service unit — answer sheets and software audit. |
| `old work/` | Earlier tasks 2–7: grade processor, student manager and other Python exercises. |

## Running CreatorOS Lite

```
cd CreatorOS_Lite_Gemini_Ready
pip install -r requirements.txt
python main.py
```

On first run the app creates `settings.json`. Add your own Gemini API key there under `"gemini_api_key"` (free from Google AI Studio).

**Note:** API keys and credentials are deliberately kept out of this repository — `settings.json` and `.env` files are gitignored.
