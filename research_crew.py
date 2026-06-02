import monkey_patch

from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import SerperDevTool
import os
from dotenv import load_dotenv

load_dotenv()

os.environ["OPENAI_API_KEY"] = "fake-key"
os.environ["GROQ_API_KEY"] = os.environ.get("GROQ_API_KEY", "")

# ── LLM string format (la bonne façon pour CrewAI) ──────
llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
    temperature=0.7,
    extra_body={}  # ← empêche l'envoi du cache_breakpoint
)# Groq = serveur qui héberge LLaMA 3.3, un modele open-source de meta gratuit et tres rapide 

search_tool = SerperDevTool()

# ── Agents ──────────────────────────────────────────────
researcher = Agent(
    role="Senior Research Analyst",
    goal="Trouver des informations précises et récentes sur le sujet donné",
    backstory="Tu es un expert en recherche avec 10 ans d'expérience.",
    tools=[search_tool],
    llm=llm,
    verbose=True,
    allow_delegation=False,
)

writer = Agent(
    role="Content Writer",
    goal="Rédiger un rapport clair, structuré et professionnel",
    backstory="Tu transformes des recherches complexes en rapports lisibles.",
    llm=llm,
    verbose=True,
    allow_delegation=False,
)

reviewer = Agent(
    role="Quality Reviewer",
    goal="Vérifier et améliorer le rapport final",
    backstory="Tu es un éditeur senior exigeant.",
    llm=llm,
    verbose=True,
    allow_delegation=False,
)

# ── Crew ────────────────────────────────────────────────
def create_crew(topic: str):
    task_research = Task(
        description=f"Recherche des informations complètes sur : {topic}. Trouve au moins 5 sources fiables.",
        expected_output="Un résumé détaillé avec les faits clés et les sources",
        agent=researcher,
    )
    task_write = Task(
        description="Rédige un rapport professionnel en Markdown : introduction, points clés, analyse, conclusion.",
        expected_output="Un rapport complet en Markdown (400-600 mots)",
        agent=writer,
        context=[task_research],
    )
    task_review = Task(
        description="Relis, corrige et améliore le rapport. Ajoute un titre accrocheur.",
        expected_output="Le rapport final amélioré en Markdown",
        agent=reviewer,
        context=[task_write],
    )
    return Crew(
        agents=[researcher, writer, reviewer],
        tasks=[task_research, task_write, task_review],
        process=Process.sequential,
        verbose=True,
        max_rpm=3,
    )

# ── Lancement ───────────────────────────────────────────
if __name__ == "__main__":
    topic = input("📌 Sur quel sujet veux-tu un rapport ? ")
    result = create_crew(topic).kickoff()

    print("\n" + "="*50)
    print("📄 RAPPORT FINAL")
    print("="*50)
    print(result)

    with open("rapport.md", "w", encoding="utf-8") as f:
        f.write(str(result))
    print("\n✅ Rapport sauvegardé dans rapport.md")