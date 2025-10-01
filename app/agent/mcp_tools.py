
from langchain_core.tools import tool
from app.agent.mcp_client import McpClient

mcp_client = McpClient()

@tool("cv_parse", return_direct=False)
async def cv_parse(file_url: str) -> dict:
    """
    Parse a CV/Resume from a PDF/DOCX file via MCP server.
    Args:
        file_url: Public or presigned URL to the CV file
    """
    return await mcp_client.call("cv.parse", {"fileUrl": file_url})


@tool("jd_parse", return_direct=False)
async def jd_parse(text: str) -> dict:
    """
    Parse a job description into structured JSON via MCP server.
    Args:
        text: Raw job description text
    """
    return await mcp_client.call("jd.parse", {"text": text})
