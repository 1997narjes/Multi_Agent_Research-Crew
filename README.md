Multi-Agent Research Crew

Un système multi-agents basé sur *CrewAI* et *Groq (LLaMA 3.3)* qui recherche automatiquement sur internet et génère des rapports professionnels en Markdown.

## 🏗️ Architecture

\
Tu tapes un sujet
        ↓
🔍 [Researcher]  →  Cherche sur Google (Serper API)
        ↓
✍️  [Writer]     →  Rédige le rapport en Markdown
        ↓
✅ [Reviewer]    →  Corrige et améliore le rapport
        ↓
📄 rapport.md sauvegardé
\

## 🛠️ Technologies

| Outil | Rôle |
|-------|------|
| CrewAI | Framework multi-agents |
| Groq | LLM gratuit (LLaMA 3.3 70B) |
| Serper | Recherche web (Google) |

## ⚙️ Installation

\
pip install crewai crewai-tools python-dotenv
\

## 🔑 Configuration .env

\
env
GROQ_API_KEY=gsk_...
SERPER_API_KEY=...
OPENAI_API_KEY=fake-key
\

## 🚀 Lancement

\
python research_crew.py
\

## ⚠️ Note

monkey_patch.py corrige un bug de compatibilité CrewAI 1.x + Groq (cache_breakpoint).