from __future__ import annotations

import inspect
import json
import logging
import uuid
from typing import Any, Callable

import streamlit as st


# -----------------------------------------------------------------------------
# Page configuration and theme
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="CareerAI | AI Career Planner",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="collapsed",
)

CAREERS = [
    "AI Engineer",
    "Agentic AI Engineer",
    "Machine Learning Engineer",
    "Data Scientist",
    "Data Analyst",
    "Prompt Engineer",
    "Generative AI Engineer",
    "Full Stack Developer",
]

EXPERIENCE_LEVELS = ["Beginner", "Intermediate", "Career Switcher"]
EDUCATION_LEVELS = [
    "High School",
    "Diploma",
    "Bachelor's Degree",
    "Master's Degree",
    "Other",
]
WEEKLY_HOURS = [
    "3–5 hours/week",
    "5–10 hours/week",
    "10–15 hours/week",
    "15–20 hours/week",
    "20+ hours/week",
]
TIMELINES = ["3 Months", "6 Months", "9 Months", "12 Months", "Flexible"]
PROJECT_DIFFICULTIES = ["Beginner", "Intermediate", "Advanced"]
PROJECT_TYPES = [
    "Web Applications",
    "AI Applications",
    "Automation",
    "Data Science",
    "Machine Learning",
    "Agentic AI",
    "Open to Anything",
]

SERVICES = {
    "Roadmap": {
        "eyebrow": "01 / LEARN WITH DIRECTION",
        "description": "Build a personalized learning roadmap to reach your desired technology career.",
        "button": "Generate Roadmap",
        "submit": "Generate My Roadmap",
        "icon": "01",
    },
    "Career Path": {
        "eyebrow": "02 / PLAN YOUR CAREER",
        "description": "Explore career progression, job roles, opportunities, and long-term growth.",
        "button": "Explore Career Path",
        "submit": "Explore My Career Path",
        "icon": "02",
    },
    "Projects": {
        "eyebrow": "03 / BUILD YOUR PORTFOLIO",
        "description": "Find practical projects that develop real-world skills and strengthen your portfolio.",
        "button": "Explore Projects",
        "submit": "Generate My Projects",
        "icon": "03",
    },
}


CUSTOM_CSS = r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
  --bg: #0E1117;
  --surface: #161B22;
  --surface-2: #1B222C;
  --green: #00C853;
  --green-2: #00A844;
  --text: #FFFFFF;
  --muted: #A0A0A0;
  --border: #2A2F36;
}

html, body, [class*="css"] {
  font-family: 'DM Sans', sans-serif;
}
.stApp {
  background: var(--bg);
  color: var(--text);
}
[data-testid="stHeader"] { background: rgba(14,17,23,0.96); }
[data-testid="stToolbar"] { right: 1rem; }
.block-container {
  max-width: 1180px;
  padding-top: 2.2rem;
  padding-bottom: 4rem;
}

h1, h2, h3, h4, .brand-name {
  font-family: 'Space Grotesk', sans-serif !important;
  letter-spacing: -0.035em;
  color: var(--text) !important;
}
p, li, label, .stMarkdown, .stCaption {
  color: var(--text);
}
.muted { color: var(--muted) !important; }
.eyebrow {
  color: var(--green);
  font-family: 'DM Sans', sans-serif;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  margin-bottom: 0.8rem;
}
.brand-row {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  margin-bottom: 2.6rem;
}
.brand-mark {
  width: 38px;
  height: 38px;
  border: 1px solid rgba(0,200,83,0.45);
  background: rgba(0,200,83,0.10);
  color: var(--green);
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 11px;
  font-size: 1.1rem;
  font-weight: 700;
}
.brand-name { font-size: 1.16rem; font-weight: 700; }
.hero-title {
  font-size: clamp(2.45rem, 5vw, 4.45rem);
  line-height: 1.04;
  font-weight: 700;
  max-width: 850px;
  margin: 0 0 1.1rem 0;
}
.hero-title span { color: var(--green); }
.hero-copy {
  color: var(--muted);
  font-size: 1.04rem;
  line-height: 1.75;
  max-width: 690px;
}
.section-kicker {
  color: var(--muted);
  font-size: 0.76rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  font-weight: 700;
  margin-bottom: 0.7rem;
}
.service-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 1.45rem 1.35rem 1.15rem 1.35rem;
  min-height: 225px;
  margin-bottom: 0.65rem;
  transition: border-color 0.2s ease, transform 0.2s ease;
}
.service-number {
  color: var(--green);
  font-family: 'Space Grotesk', sans-serif;
  font-size: 0.8rem;
  letter-spacing: 0.12em;
  margin-bottom: 1.3rem;
}
.service-title {
  font-family: 'Space Grotesk', sans-serif;
  font-size: 1.35rem;
  font-weight: 700;
  margin-bottom: 0.55rem;
}
.service-copy {
  color: var(--muted);
  font-size: 0.91rem;
  line-height: 1.6;
  min-height: 68px;
}
.page-panel {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 1.35rem 1.5rem;
}
.st-key-answer_container {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 1.5rem;
}
.small-label {
  color: var(--muted);
  font-size: 0.78rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  font-weight: 700;
}
hr { border-color: var(--border) !important; }

/* Streamlit widgets */
.stTextInput label, .stTextArea label, .stSelectbox label, .stRadio label {
  color: #E9EDF2 !important;
  font-weight: 600 !important;
}
.stTextInput input, .stTextArea textarea, .stSelectbox [data-baseweb="select"] > div {
  background: #10151C !important;
  color: #FFFFFF !important;
  border-color: var(--border) !important;
  border-radius: 9px !important;
}
.stTextInput input:focus, .stTextArea textarea:focus {
  border-color: var(--green) !important;
  box-shadow: 0 0 0 1px var(--green) !important;
}
[data-baseweb="popover"] { background: var(--surface) !important; }
[data-baseweb="menu"] { background: var(--surface) !important; }
[data-baseweb="menu"] * { color: white !important; }
.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
  border-radius: 9px;
  min-height: 2.75rem;
  font-weight: 700;
  border: 1px solid var(--green) !important;
  background: var(--green) !important;
  color: #061109 !important;
  transition: all 0.18s ease;
}
.stButton > button:hover, .stFormSubmitButton > button:hover, .stDownloadButton > button:hover {
  background: var(--green-2) !important;
  border-color: var(--green-2) !important;
  color: #FFFFFF !important;
}
.stButton > button:focus, .stFormSubmitButton > button:focus {
  box-shadow: 0 0 0 2px rgba(0,200,83,0.22) !important;
}
[data-testid="stForm"] {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 15px;
  padding: 1.25rem 1.4rem 1.35rem 1.4rem;
}
[data-testid="stExpander"] {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 10px;
}
[data-testid="stAlert"] { border-radius: 10px; }
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 { margin-top: 1.2rem; }
[data-testid="stMarkdownContainer"] a { color: var(--green) !important; }
.stProgress > div > div > div > div { background: var(--green); }
footer { visibility: hidden; }

@media (max-width: 700px) {
  .block-container { padding-left: 1rem; padding-right: 1rem; }
  .hero-title { font-size: 2.5rem; }
  .service-card { min-height: unset; }
}

/* Dark, structured answer view inspired by the reference layout */
.st-key-answer_container, .st-key-answer_container [data-testid="stMarkdownContainer"] {
  color: #E8EDF3 !important;
}
.st-key-answer_container {
  background: #161B22 !important;
  border: 1px solid #2A2F36 !important;
  border-radius: 16px !important;
  padding: 1.5rem 1.6rem !important;
}
.st-key-answer_container h1, .st-key-answer_container h2, .st-key-answer_container h3, .st-key-answer_container h4 {
  color: #F4F7FA !important;
}
.st-key-answer_container h2 {
  border-bottom: 1px solid #2A2F36;
  padding-bottom: .65rem;
}
.st-key-answer_container table {
  width: 100% !important;
  border-collapse: collapse !important;
  border: 1px solid #34566B !important;
  border-radius: 10px !important;
  overflow: hidden !important;
  background: #132B3A !important;
}
.st-key-answer_container thead tr th {
  background: #16465C !important;
  color: #EAB54A !important;
  font-weight: 700 !important;
  border: 1px solid #34566B !important;
  padding: .8rem !important;
}
.st-key-answer_container tbody tr td {
  background: #163448 !important;
  color: #E7F1F8 !important;
  border: 1px solid #34566B !important;
  padding: .8rem !important;
  vertical-align: top !important;
}
.st-key-answer_container tbody tr:nth-child(even) td { background: #1A3A4F !important; }
.st-key-answer_container blockquote {
  background: #1B222C !important;
  border-left: 4px solid #00C853 !important;
  padding: .7rem 1rem !important;
  color: #E8EDF3 !important;
}
.st-key-answer_container code, .st-key-answer_container pre {
  background: #10151C !important;
  color: #D6E4EF !important;
  border: 1px solid #2A2F36 !important;
}
.st-key-answer_container a { color: #00C853 !important; }
.st-key-answer_container li::marker { color: #00C853; }
[data-testid="stMarkdownContainer"] table { color: #E8EDF3 !important; }

</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Streamlit's native text widgets do not expose a spellcheck parameter. This small
# same-origin helper disables browser spellcheck/autocorrect for all app inputs,
# including widgets rendered after navigation or form submission.
st.iframe(
    """
    <script>
    (() => {
      try {
        const parentWindow = window.parent;
        const parentDocument = parentWindow.document;
        const disableSpellcheck = () => {
          parentDocument.querySelectorAll('input, textarea, [contenteditable="true"]').forEach((el) => {
            el.setAttribute('spellcheck', 'false');
            el.setAttribute('autocorrect', 'off');
            el.setAttribute('autocapitalize', 'off');
            el.spellcheck = false;
          });
        };
        disableSpellcheck();
        if (!parentWindow.__careerAISpellcheckObserver) {
          parentWindow.__careerAISpellcheckObserver = new MutationObserver(disableSpellcheck);
          parentWindow.__careerAISpellcheckObserver.observe(parentDocument.body, {
            childList: true,
            subtree: true
          });
        }
      } catch (error) {
        // If the browser blocks parent-frame access, the app remains fully usable.
      }
    })();
    </script>
    """,
    height=300,
)


# -----------------------------------------------------------------------------
# Session state
# -----------------------------------------------------------------------------
def initialize_state() -> None:
    defaults = {
        "page": "home",
        "selected_service": None,
        "user_profile": {},
        "generated_response": "",
        "generation_error": "",
        "last_prompt": "",
        "generation_count": 0,
        "agent_thread_id": None,
        "form_name": "",
        "form_career": CAREERS[0],
        "form_skills": "",
        "form_preferences": "",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
    # Each browser session gets its own LangGraph conversation/checkpoint thread.
    if not st.session_state.agent_thread_id:
        st.session_state.agent_thread_id = uuid.uuid4().hex


initialize_state()


def go_home() -> None:
    st.session_state.page = "home"
    st.session_state.selected_service = None
    st.session_state.generation_error = ""


def choose_service(service: str) -> None:
    st.session_state.selected_service = service
    st.session_state.page = "form"
    st.session_state.generation_error = ""


def show_brand() -> None:
    st.markdown(
        """
        <div class="brand-row">
          <div class="brand-mark">C</div>
          <div class="brand-name">CareerAI</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# -----------------------------------------------------------------------------
# Existing agent integration
# -----------------------------------------------------------------------------
@st.cache_resource(show_spinner=False)
def load_existing_agent() -> Any:
    """Load the user's existing agent. No agent is created or duplicated here."""
    from agent import get_agent  # required project integration

    return get_agent()


def _agent_config() -> dict[str, dict[str, str]]:
    """Return the per-session LangGraph checkpoint configuration."""
    thread_id = st.session_state.get("agent_thread_id")
    if not thread_id:
        thread_id = uuid.uuid4().hex
        st.session_state.agent_thread_id = thread_id
    return {"configurable": {"thread_id": str(thread_id)}}


def _call_with_prompt(method: Callable[..., Any], prompt: str, method_name: str) -> Any:
    """Call a common agent method and pass LangGraph checkpoint config when supported."""
    agent_config = _agent_config()
    try:
        signature = inspect.signature(method)
    except (ValueError, TypeError):
        # Compiled LangGraph invoke methods accept config; use it even when wrapped.
        if method_name == "invoke":
            return method({"messages": [{"role": "user", "content": prompt}]}, config=agent_config)
        return method(prompt)

    parameters = [
        p for p in signature.parameters.values()
        if p.kind in (inspect.Parameter.POSITIONAL_ONLY,
                      inspect.Parameter.POSITIONAL_OR_KEYWORD,
                      inspect.Parameter.KEYWORD_ONLY)
    ]
    required = [p for p in parameters if p.default is inspect.Parameter.empty]
    names = {p.name.lower(): p for p in parameters}
    accepts_config = (
        "config" in names
        or any(p.kind == inspect.Parameter.VAR_KEYWORD for p in signature.parameters.values())
    )

    # Common parameter names used by AI agent libraries.
    prompt_names = ("message", "prompt", "query", "input", "inputs", "text", "task", "question")
    selected_name = next((name for name in prompt_names if name in names), None)

    if method_name == "invoke":
        # LangGraph compiled graphs typically expect a state dictionary plus config.
        if selected_name in ("input", "inputs") or not selected_name:
            payload = {"messages": [{"role": "user", "content": prompt}]}
            if accepts_config:
                return method(payload, config=agent_config)
            return method(payload)
        kwargs = {selected_name: prompt}
        if accepts_config:
            kwargs["config"] = agent_config
        return method(**kwargs)

    if selected_name:
        kwargs = {selected_name: prompt}
        if accepts_config:
            kwargs["config"] = agent_config
        return method(**kwargs)

    if required:
        first = required[0]
        if first.kind == inspect.Parameter.KEYWORD_ONLY:
            kwargs = {first.name: prompt}
            if accepts_config:
                kwargs["config"] = agent_config
            return method(**kwargs)
        if accepts_config:
            return method(prompt, config=agent_config)
        return method(prompt)

    # A method with no required prompt parameter may still accept a positional query.
    if parameters:
        first = parameters[0]
        if first.kind == inspect.Parameter.KEYWORD_ONLY:
            kwargs = {first.name: prompt}
            if accepts_config:
                kwargs["config"] = agent_config
            return method(**kwargs)
        if accepts_config:
            return method(prompt, config=agent_config)
        return method(prompt)
    return method()


def _extract_text(response: Any) -> str:
    """Normalize common agent response formats into displayable Markdown."""
    if response is None:
        return ""
    if isinstance(response, str):
        return response.strip()
    if isinstance(response, bytes):
        return response.decode("utf-8", errors="replace").strip()
    if isinstance(response, list):
        parts = []
        for item in response:
            if isinstance(item, dict):
                if item.get("type") == "text":
                    parts.append(str(item.get("text", "")))
                elif "text" in item:
                    parts.append(str(item.get("text", "")))
            elif isinstance(item, str):
                parts.append(item)
            else:
                extracted = _extract_text(item)
                if extracted:
                    parts.append(extracted)
        return "\n\n".join(part.strip() for part in parts if part.strip()).strip()
    if isinstance(response, dict):
        # LangGraph commonly returns a messages state. Prefer its final message.
        messages = response.get("messages")
        if isinstance(messages, list) and messages:
            for msg in reversed(messages):
                content = getattr(msg, "content", None)
                if content is None and isinstance(msg, dict):
                    content = msg.get("content")
                extracted = _extract_text(content)
                if extracted:
                    return extracted
        for key in ("content", "output", "answer", "response", "text", "result", "final_output"):
            value = response.get(key)
            if value is not None:
                extracted = _extract_text(value)
                if extracted:
                    return extracted
        return "```json\n" + json.dumps(response, indent=2, ensure_ascii=False, default=str) + "\n```"

    for attribute in ("content", "output", "answer", "response", "text", "result", "final_output"):
        value = getattr(response, attribute, None)
        if value is not None and value is not response:
            extracted = _extract_text(value)
            if extracted:
                return extracted

    # Some libraries expose a message object with a content field.
    message = getattr(response, "message", None)
    if message is not None and message is not response:
        extracted = _extract_text(message)
        if extracted:
            return extracted

    return str(response).strip()


def run_existing_agent(prompt: str) -> str:
    """Send a prompt to the existing get_agent() result and return its response."""
    agent = load_existing_agent()
    method_names = ("run", "invoke", "chat", "query", "generate", "ask", "complete")

    for method_name in method_names:
        method = getattr(agent, method_name, None)
        if callable(method):
            result = _call_with_prompt(method, prompt, method_name)
            output = _extract_text(result)
            if output:
                return output
            raise RuntimeError(
                f"The existing agent's `{method_name}()` method returned no displayable content. "
                "Check that this method returns the generated response rather than only printing it."
            )

    if callable(agent):
        result = _call_with_prompt(agent, prompt, "call")
        output = _extract_text(result)
        if output:
            return output

    available = [name for name in method_names if callable(getattr(agent, name, None))]
    raise RuntimeError(
        "Could not find a supported response method on the object returned by get_agent(). "
        "Expected one of: run, invoke, chat, query, generate, ask, or complete."
    )


# -----------------------------------------------------------------------------
# Prompt construction
# -----------------------------------------------------------------------------
def build_prompt(service: str, profile: dict[str, str]) -> str:
    user_context = f"""
USER PROFILE
- Name: {profile['name']}
- Target career: {profile['career']}
- Current skills: {profile['skills'] or 'Not specified yet'}
- Experience level: {profile['experience']}
- Education: {profile['education']}
- Learning preferences / interests: {profile['preferences'] or 'No specific preference stated'}
- Weekly learning time: {profile['weekly_hours']}
- Target timeline: {profile['timeline']}
""".strip()

    common = """
INSTRUCTIONS
Create a practical, personalized, technically accurate response using the profile above.
Be specific to the selected career and the user's current level. Prioritize skills in a sensible
learning order, explain unfamiliar technical terms briefly, and avoid generic motivational filler.
State assumptions where necessary. Do not invent certifications, job openings, salary figures,
statistics, or guaranteed career outcomes. Use clear Markdown headings, lists, and tables where useful.
Make the result actionable for the user's available weekly learning time.
""".strip()

    if service == "Roadmap":
        service_brief = """
SERVICE: PERSONALIZED LEARNING ROADMAP
Build a realistic, sequential roadmap for the selected target career. Include:
1. A short destination summary and starting-point assessment.
2. Learning phases in the recommended order, with estimated duration for each phase.
3. Skills and the specific topics to learn within each skill.
4. Tools, platforms, libraries, and technologies to become familiar with.
5. Practical exercises and projects for every relevant phase.
6. Milestones and measurable progress checkpoints.
7. A weekly or monthly study schedule aligned with the stated time commitment and target timeline.
8. Portfolio and job-readiness preparation, including how to demonstrate competence.
9. Recommended learning resources where appropriate; do not fabricate resource URLs.
10. A realistic note about what may or may not be achievable within the requested timeline.
Present the roadmap prominently in a compact, readable Markdown table with these exact columns:
| Timeline | Learning focus | Suggested activity |
Use week ranges (or month ranges) for the timeline. The table must be the first substantial section after
an introductory personalized summary, similar to a clean roadmap slide. Then expand each phase underneath
with key topics, tools, practice, a mini-project, and a measurable milestone. Distinguish essential skills
from optional specializations. Keep the table and all headings suitable for a dark UI; do not use HTML styling.
""".strip()
    elif service == "Career Path":
        service_brief = """
SERVICE: CAREER PATH GUIDE
Create a detailed guide to the selected career. Include:
1. Career overview and what professionals do in their day-to-day work.
2. Core technical skills and important soft skills.
3. Beginner, intermediate, and advanced roles, with example job titles and responsibilities.
4. A logical career progression showing how someone can move between roles.
5. Relevant industries and types of organizations that hire for this work.
6. Common tools, platforms, languages, and technologies.
7. Factors that influence compensation and salary-growth direction. Avoid exact salary claims unless reliable
   information is available; explain that location, company, experience, and specialization matter.
8. Future scope, opportunities, and likely areas of change in the field.
9. Skills or evidence that help candidates stand out (projects, internships, experience, communication, etc.).
10. A recommended personal learning and career strategy based on the user's profile.
Keep the advice grounded and distinguish established role requirements from emerging trends.
""".strip()
    else:
        service_brief = f"""
SERVICE: PORTFOLIO PROJECT GENERATOR
Additional project preferences:
- Project difficulty: {profile['project_difficulty']}
- Preferred project type: {profile['project_type']}

Generate several suitable portfolio projects, ideally with a sensible mix of difficulty when appropriate.
For every project include:
1. Project title and difficulty.
2. Overview and the real problem it solves.
3. Objectives and expected final outcome.
4. Recommended technologies and tools.
5. Prerequisite skills.
6. Main features and optional advanced features.
7. A step-by-step implementation plan.
8. Architecture or component design when relevant.
9. Suggested folder structure when relevant.
10. API, dataset, model, or other external requirements where applicable.
11. Testing and deployment suggestions.
12. How to document and present the project in a portfolio or GitHub README.
Make the projects achievable with the user's current skills and weekly time commitment. Explain which project
would be best to build first and why. Do not invent API credentials or imply paid services are free.
""".strip()

    return f"You are a senior technology career mentor and practical technical learning advisor.\n\n{user_context}\n\n{common}\n\n{service_brief}"


# -----------------------------------------------------------------------------
# Reusable UI helpers
# -----------------------------------------------------------------------------
def render_home() -> None:
    show_brand()
    st.markdown(
        '<div class="eyebrow">CAREER PLANNING, REIMAGINED</div>'
        '<div class="hero-title">Build your future in <span>technology.</span></div>'
        '<div class="hero-copy">CareerAI turns your goals, current skills, and available learning time '
        'into a clear plan of action. Choose a service to get started.</div>',
        unsafe_allow_html=True,
    )
    st.write("")
    st.write("")
    st.markdown('<div class="section-kicker">CHOOSE YOUR STARTING POINT</div>', unsafe_allow_html=True)

    columns = st.columns(3, gap="large")
    for column, (service, details) in zip(columns, SERVICES.items()):
        with column:
            st.markdown(
                f"""
                <div class="service-card">
                  <div class="service-number">{details['eyebrow']}</div>
                  <div class="service-title">{service}</div>
                  <div class="service-copy">{details['description']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button(details["button"], key=f"choose_{service.lower().replace(' ', '_')}", use_container_width=True):
                choose_service(service)
                st.rerun()

    st.write("")
    st.markdown(
        '<p class="muted" style="font-size:0.82rem; text-align:center; margin-top:1.2rem;">'
        'Personalized guidance • Practical learning • Portfolio-focused growth</p>',
        unsafe_allow_html=True,
    )


def render_form() -> None:
    service = st.session_state.selected_service
    if service not in SERVICES:
        st.session_state.page = "home"
        st.rerun()
        return

    show_brand()
    top_left, top_right = st.columns([4, 1])
    with top_left:
        st.markdown(f'<div class="eyebrow">{SERVICES[service]["eyebrow"]}</div>', unsafe_allow_html=True)
        st.title(f"Let's plan your {service.lower()}.")
        st.markdown('<p class="muted">Tell us a little about yourself so the guidance can match your starting point and goals.</p>', unsafe_allow_html=True)
    with top_right:
        if st.button("← Home", key="form_home", use_container_width=True):
            go_home()
            st.rerun()

    with st.form(key=f"form_{service.lower().replace(' ', '_')}"):
        st.markdown("#### Your profile")
        name_col, career_col = st.columns(2)
        with name_col:
            name = st.text_input("Enter your name", placeholder="Your name", key="form_name")
        with career_col:
            career = st.selectbox("Target career", CAREERS, key="form_career")

        skills = st.text_area(
            "What skills do you currently have?",
            placeholder="Python, HTML, SQL, communication, machine learning... or write 'No skills yet'.",
            height=95,
            key="form_skills",
        )

        experience_col, education_col = st.columns(2)
        with experience_col:
            experience = st.selectbox("Experience level", EXPERIENCE_LEVELS, key="form_experience")
        with education_col:
            education = st.selectbox("Education", EDUCATION_LEVELS, key="form_education")

        preferences = st.text_area(
            "Learning preferences and interests",
            placeholder="What do you enjoy learning? Any specific topics, tools, or areas you want to focus on?",
            height=90,
            key="form_preferences",
        )

        time_col, timeline_col = st.columns(2)
        with time_col:
            weekly_hours = st.selectbox("Weekly time commitment", WEEKLY_HOURS, key="form_weekly_hours")
        with timeline_col:
            timeline = st.selectbox("Target timeline", TIMELINES, key="form_timeline")

        project_difficulty = None
        project_type = None
        if service == "Projects":
            st.markdown("---")
            st.markdown("#### Project preferences")
            difficulty_col, type_col = st.columns(2)
            with difficulty_col:
                project_difficulty = st.selectbox("Project difficulty", PROJECT_DIFFICULTIES, key="form_project_difficulty")
            with type_col:
                project_type = st.selectbox("Preferred project type", PROJECT_TYPES, key="form_project_type")

        submitted = st.form_submit_button(SERVICES[service]["submit"], use_container_width=True)

    if submitted:
        if not name.strip():
            st.error("Please enter your name before continuing.")
            return

        profile = {
            "name": name.strip(),
            "career": career,
            "skills": skills.strip(),
            "experience": experience,
            "education": education,
            "preferences": preferences.strip(),
            "weekly_hours": weekly_hours,
            "timeline": timeline,
        }
        if service == "Projects":
            profile["project_difficulty"] = project_difficulty
            profile["project_type"] = project_type

        prompt = build_prompt(service, profile)
        st.session_state.user_profile = profile
        st.session_state.last_prompt = prompt
        st.session_state.generated_response = ""
        st.session_state.generation_error = ""

        try:
            with st.spinner(f"CareerAI is preparing your {service.lower()}..."):
                response = run_existing_agent(prompt)
            st.session_state.generated_response = response
            st.session_state.generation_count += 1
            st.session_state.page = "results"
            st.rerun()
        except Exception:
            logging.exception("CareerAI generation failed")
            st.session_state.generation_error = "generation_failed"
            st.error("CareerAI couldn't generate your result. Please try again. If the problem continues, check your agent configuration.")


def render_results() -> None:
    service = st.session_state.selected_service
    profile = st.session_state.user_profile
    response = st.session_state.generated_response

    show_brand()
    left, right = st.columns([4, 1])
    with left:
        st.markdown('<div class="eyebrow">YOUR PERSONALIZED RESULT</div>', unsafe_allow_html=True)
        st.title(f"Your {service.lower()} is ready.")
        if profile:
            st.markdown(
                f'<p class="muted">Prepared for <strong style="color:#FFFFFF">{profile.get("name", "")}</strong>'
                f' · {profile.get("career", "")}</p>',
                unsafe_allow_html=True,
            )
    with right:
        if st.button("← Home", key="results_home", use_container_width=True):
            go_home()
            st.rerun()

    if not response:
        st.warning("There is no generated result to display. Please submit the form again.")
    else:
        with st.container(key="answer_container"):
            st.markdown(response)
        safe_service = service.lower().replace(" ", "_")
        st.write("")
        download_col, regenerate_col, edit_col = st.columns([1.4, 1.2, 1.2])
        with download_col:
            st.download_button(
                "Download as Markdown",
                data=response,
                file_name=f"careerai_{safe_service}.md",
                mime="text/markdown",
                use_container_width=True,
            )
        with regenerate_col:
            if st.button("Regenerate", key="regenerate_result", use_container_width=True):
                try:
                    with st.spinner("Generating a fresh result..."):
                        new_response = run_existing_agent(st.session_state.last_prompt)
                    st.session_state.generated_response = new_response
                    st.session_state.generation_count += 1
                    st.rerun()
                except Exception:
                    logging.exception("CareerAI regeneration failed")
                    st.error("Unable to generate a fresh result right now. Please try again.")
        with edit_col:
            if st.button("Edit my answers", key="edit_answers", use_container_width=True):
                st.session_state.page = "form"
                st.rerun()

    st.caption(f"Generation {st.session_state.generation_count} · Review AI-generated guidance and verify important decisions independently.")


# -----------------------------------------------------------------------------
# App routing
# -----------------------------------------------------------------------------
if st.session_state.page == "home":
    render_home()
elif st.session_state.page == "form":
    render_form()
elif st.session_state.page == "results":
    render_results()
else:
    st.session_state.page = "home"
    st.rerun()
