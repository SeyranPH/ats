from langgraph.graph import StateGraph
from langgraph.prebuilt import ToolNode
from langchain_openai import ChatOpenAI

from app.agent.mcp_tools import cv_parse, jd_parse
from app.agent.ats_tool import ats_score_tool

tools = [cv_parse, jd_parse, ats_score_tool]

model = ChatOpenAI(model="gpt-4o-mini").bind_tools(tools)

graph = StateGraph()
graph.add_node("tools", ToolNode(tools=tools))
graph.add_edge("start", "tools")
graph.add_edge("tools", "end")

ats_agent = graph.compile(model)


async def run_agent(cv_path: str, jd_text: str, mode: str):
    prompt = f"""
    You are an ATS evaluation assistant.
    Mode: {mode}.
    1. Parse the CV from file: {cv_path}
    2. Parse the Job Description: {jd_text[:500]}...
    3. Score the match between CV and JD.
    4. If mode requires, suggest improvements.

    Always return structured JSON with keys:
    - parsed_cv
    - parsed_jd
    - scores
    - suggestions (optional)
    """

    result = await ats_agent.ainvoke({"messages": [{"role": "user", "content": prompt}]})
    return result
