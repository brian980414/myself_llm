# app.py
from __future__ import annotations
import os
from typing import Dict, List, Any
import streamlit as st

# ===== Base Config =====
st.set_page_config(
    page_title="Brian Restrepo — AI & Full-Stack",
    page_icon="🤖",
    layout="wide"
)

# ===== CSS (clean & minimal) =====
st.markdown("""
<style>
#MainMenu, footer, header {visibility: fixed;}
.block-container {max-width: 1180px; padding-top: 1.5rem;}
.card {border-radius: 18px; padding: 1.1rem 1.2rem; border: 1px solid rgba(140,140,140,.2); background: rgba(250,250,250,.75);}
.badge {display:inline-block; padding:.25rem .6rem; border-radius:999px; border:1px solid rgba(0,0,0,.1); margin-right:.4rem; font-size:.85rem;}
.kpi {font-weight:700; font-size:1.25rem;}
.small {font-size:.9rem; color:#555;}
hr {border: none; height: 1px; background: #eee; margin: 1rem 0;}
a {text-decoration: none;}
</style>
""", unsafe_allow_html=True)

# ===== Session State =====
st.session_state.setdefault("user_prompt_history", [])
st.session_state.setdefault("chat_answers_history", [])
st.session_state.setdefault("chat_history", [])  # for RAG backend

# ===== Try importing your real backend =====
RUN_LLM_AVAILABLE = True
try:
    from backend.core import run_llm as real_run_llm
except Exception:
    RUN_LLM_AVAILABLE = False

def run_llm(query: str) -> Dict[str, Any]:
    """
    Wrapper: Uses backend.core.run_llm if available, otherwise a development mock.
    Must return {"result": str, "source_documents": List[Document-like]}
    """
    if RUN_LLM_AVAILABLE:
        return real_run_llm(query=query, chat_history=st.session_state["chat_history"])
    
    # --- Friendly mock (for UI dev) ---
    fake_sources = [{"metadata": {"source": "data_source.txt"}}]
    demo = (
        "Proposal (demo): I would use Django for the backend and orchestrate an agent "
        "with LangGraph + LangChain (RAG in Chroma). If the workflow requires ERP/CRM, "
        "I would integrate Dynamics 365 (C# plugins + PCF TypeScript). Infrastructure on "
        "Proxmox VE with Docker containers. Benefits: shorter cycle time and better traceability."
    )
    return {"result": demo, "source_documents": fake_sources}

# ===== Visual Helpers =====
def project_card(title: str, summary: str, stack: List[str], links: Dict[str, str]):
    st.markdown(f"""
    <div class="card" style="margin: 10px; opacity:0.8; color: black;">
      <h4 style="margin:0;">{title}</h4>
      <p style="margin:.25rem 0 0.6rem;">{summary}</p>
      <div style="margin:.4rem 0 .6rem;">
        {''.join([f"<span class='badge' style='background: #B2FFAB; color: black;'>{tech}</span>" for tech in stack])}
      </div>
    </div>
    """, unsafe_allow_html=True)

def create_source_strings(source_url: List[str] | set[str]) -> str:
    if not source_url:
        return "No sources found."
    if isinstance(source_url, set):
        sources_list = sorted(list(source_url))
    else:
        sources_list = sorted(source_url)
    out = "Sources:\n"
    for i, s in enumerate(sources_list):
        out += f"{i+1}. {s}\n"
    return out

# ===== Sidebar / Navigation =====
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Investigate For",
    ["🏠 Home", "💼 Worked Projects", "🤖 RAG Demo", "🧠 Skills & Experience", "📬 Contact Me"],
    index=2
)

# ===== HERO section (on all pages) =====
col1, col2 = st.columns([2,1], vertical_alignment="center")
with col1:
    st.title("Brian Felipe Restrepo 👨🏻‍💻")
    st.subheader("Full-Stack Developer (Django + JS) • Dynamics 365 (C3 Plugins and TypeScript PCFs) • AI Agents (LangChain, LangGraph & RAG 🦾)")
    st.write(
        "I build AI + Backend systems with Django, C# plugins, TypeScript PCF and Web Resources for Dynamics 365, LangChain/LangGraph and Proxmox VE. "
        "Focus on RAG, AI Agents automation, and delivering real business impact."
    )
    c1, c2, c3 = st.columns([1,1,1])
    with c1:
        st.link_button("📧 Email", "mailto:b_restrepo7@hotmail.com")
    with c2:
        st.link_button("🌐 LinkedIn Profile", "https://www.linkedin.com/in/brian-felipe-restrepo-9457b4230/")
    with c3:
        st.link_button("💻 GitHub Repositories", "https://github.com/brian980414/DevOps-Files")
with col2:
    st.metric("Experience (years)", "3.4", help="40 total months")
    st.metric("Key Stack", "")
    st.subheader("Django, Dynamics, LangChain, LangGraph, Docker, VM, Proxmox VE and JavaScript")

st.divider()

# ===== Pages =====
if page == "🏠 Home":
    st.header("Value Proposition")
    st.markdown("""
        - **Robust backend with Django**: Clean APIs, Reports with Pandas, and automations with any tool you need.
        - **ERP with Dynamics 365**: Dataverse, C# Plugins, PCF (TypeScript), Web Resources (JS), Business Rules, Customizations, etc.
        - **AI Agents & RAG**: LangChain + LangGraph + Chroma to search, reason, and act.
        - **Infrastructure**: Proxmox VE + Docker; simple and portable deployment.
        - **Results**: Faster delivery cycles, better decisions, and full traceability.
    """)
    st.info("Tip: Check the **RAG Demo** tab to see how the agent answers questions about my experience.")

elif page == "💼 Worked Projects":
    st.header("Highlighted Projects")
    project_card(
        "Opportunity Match AI (in develope)",
        "Contract-to-skill match evaluation using RAG (Chroma) and LangGraph orchestration.",
        ["LangChain", "LangGraph", "Chroma", "Django", "Next.js", "Fast API"],
        {"(demo)": "#", "(repo)": "#"}
    )
    project_card(
        "Automated Coaching",
        "Interview transcription + AI feedback (Teams/3CX) with dashboard and PDFs.",
        ["LangGraph", "FastAPI", "Django", "Postgres", "Linux Aministration", "Microsoft Graph"],
        {"(demo)": "#", "(repo)": "#"}
    )
    project_card(
        "Dynamics 365 ERP Vision",
        "Finance Apps, C# plugins, PCF TypeScript; Dataverse integration with Python/Django.",
        ["Dynamics 365", "C#", "PCF", "Dataverse", "Django", "Pandas"],
        {"(repo docs)": "#"}
    )
    project_card(
        "System Migration",
        "3cx from AWS to Azure, Moving VM from old to new servers in Proxmox VE appling Cloudflare changes.",
        ["3cx", "AWS", "Azure", "Debian", "Linux", "Proxmox VE", "Proxmox Backup Server"],
        {"(repo docs)": "#"}
    )
    project_card(
        "HelpDesk and Inventory",
        "GLPI services to keep inventory and API integration.",
        ["GLPI", "JS Chrome Extention", "API", "Docker", "Maria DB", "Cloudflare"],
        {"(repo docs)": "#"}
    )

elif page == "🤖 RAG Demo":
    st.header("Ask the agent about my experience adn projects I have been involved.")
    st.caption("The agent prioritizes: **Django ▸ Dynamics 365 ▸ LangChain ▸ LangGraph ▸ Proxmox VE** and explains solutions Brian is able to make.")

    # Chat input (clears itself)
    user_msg = st.chat_input("Type your question (e.g. 'What are Brian's Skills?')")
    if user_msg:
        with st.spinner("🤖 Analyzing with RAG and preparing response…"):
            resp = run_llm(user_msg)
            sources = {getattr(d, "metadata", {}).get("source", "unknown") for d in resp.get("source_documents", [])}
            formatted = f"{resp['result']}\n\n{create_source_strings(sources)}"

            # Save newest first
            st.session_state["user_prompt_history"].insert(0, user_msg)
            st.session_state["chat_answers_history"].insert(0, formatted)
            st.session_state["chat_history"].append(("human", user_msg))
            st.session_state["chat_history"].append(("ai", resp["result"]))
        st.rerun()

    # Render history (newest → oldest)
    if st.session_state["chat_answers_history"]:
        for answer, prompt_txt in zip(st.session_state["chat_answers_history"], st.session_state["user_prompt_history"]):
            st.chat_message("user").write(prompt_txt)
            st.chat_message("assistant").write(answer)
    else:
        st.success("No questions yet? Start the chat!")

elif page == "🧠 Skills & Experience":
    st.header("Skills (priority)")
    for cat, skills in [
        ("Back/AI", ["Django", "Fast API", "Flask", "LangChain", "LangGraph", "RAG/Chroma", "C# (Starting)"]),
        ("ERP", ["Dynamics 365", "Dataverse", "C# Plugins", "TypeScript PCF", "Web Resources","DB architecture"]),
        ("Infrastructure", ["Proxmox VE", "Linux Servers", "Docker/Compose", "AWS/Azure (basic)", "Kubernetes", "Jenkins"]),
        ("Data/BI", ["Pandas", "Openpyxl", "Power BI", "Grafana", "Seaborn"]),
    ]:
        st.markdown(
            f"**{cat}**: " + " ".join([f"<span class='badge'>{s}</span>" for s in skills]),
            unsafe_allow_html=True
        )

    st.subheader("Experience")
    st.markdown("""
        - **Resolute Solutions — Full Stack Developer** (2025-05-01 → Currently)
          Migrations in Proxmox VE, 3CX AWS→Azure. In progress: Opportunity Match AI (Django + LangChain + LangGraph + Chroma), DataBases Architecture.
        - **Resolute Solutions — IT Backend Developer** (2023-09-05 → 2025-04-30, 19 months)
          Automated coaching (Teams/3CX → AI feedback), Django/Next roles & permissions, Chrome extensions, Grafana, Help Desk, Power Apps/Automate, Dynamics (Dataverse + C#/PCF), GLPI Docker.
        - **Plena Global Holdings — IT Application Analyst** (2022-04-19 → 2023-08-31, 16 months)
          Web apps (Flask/React), Redux, RTK Query, MySQL, integrations, Power BI, agile practices.
    """
    )

elif page == "📬 Contact Me":
    st.header("Contact")
    st.write("Thanks for visiting my past performance 🙌")
