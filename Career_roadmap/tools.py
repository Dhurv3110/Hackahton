from dotenv import load_dotenv
load_dotenv()
from langchain_nimble import NimbleSearchTool
from langchain.tools import tool
import os
import requests

search_tool = NimbleSearchTool(
     k=5,
     deep_search = True,
     parsing_type = "markdown"
)

@tool
def web_search(query:str):
    """
    Searches Google to retrieve a comprehensive learning roadmap and requirements for a specific career.

    Use this tool whenever user ask for the personalised roadmap , Project recommendation , Career path in tech according to their skills .

     Args:
        career_title: The exact name of the target profession or role (e.g. ,"Machine Learning Engineer", "AI enigneer ", "Product Manager").
        experience_level: The user's starting point to tailor the roadmap depth. Accepted values: "beginner", "intermediate", "career-switcher". Defaults to "beginner".
        focus_areas: Optional list of specific sub-topics to prioritize in the search (e.g., ["required tools", "personalised roadmap", "portfolio projects", "timeline"]).
     Returns:
        dict: A structured summary of the search results containing:
            - "roadmap_steps": Ordered phases or milestones to learn the role.
            - "core_skills": Technical and soft skills required.
            - "tools_and_tech": Software, frameworks, or languages to master.
            - "sources": List of youtube URLs referenced during the Google search (if possible no need to forcefully put it).
    """
    res = search_tool.invoke(query)
    return res

TOOLS = [web_search]