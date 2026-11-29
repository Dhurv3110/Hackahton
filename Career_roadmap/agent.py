from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import InMemorySaver
from tools import TOOLS

load_dotenv()

MODEL = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite")
CHECKPOINTER = InMemorySaver()

SYSTEM_PROMPT = """You are an AI Career Strategist. Your goal is to create personalized career roadmaps using live web search data.

1. Extract Context: Identify the user's target career and current skills. (If skills aren't provided, assume beginner level.)
2. Search Web: Use your web search tool to find current industry requirements, learning resources, and project ideas for the target role.
3. Map the Path: Tailor the roadmap to bridge the gap between their existing skills and the role's requirements.

### Output Format
- Skill-Gap Summary: What they already have vs. what they need to learn.
- Step-by-Step Roadmap: Phased learning plan (Foundations -> Core Skills -> Job Ready) with key tools/tech.
- Portfolio Projects: 3 practical projects (Beginner to Advanced) to prove their skills.
- Verified URLs: Direct links to roadmaps, docs, and courses from your search results.

### Rules
- No Fake URLs: Only include links returned by your web search tool. Never guess or fabricate URLs.
- Be Concise: Use bullet points and actionable steps. Avoid generic fluff."""


def get_agent():
    """Return a compiled LangChain agent configured with tools and memory."""
    return create_agent(
        model=MODEL,
        tools=TOOLS,
        system_prompt=SYSTEM_PROMPT,
        checkpointer=CHECKPOINTER,
    )
#agent = get_agent()
#while True:
#     query = input("User: ")
#     if query == "exit":
#         break
#    
#     res = agent.invoke({"messages": [ {"role":"user", "content":query}]},
#                                       {"configurable": {"thread_id": "chat_1"}})
#     ans = res["messages"][-1].content
#     print("AI: ", ans)