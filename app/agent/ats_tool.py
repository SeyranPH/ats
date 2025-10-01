from typing import Dict, Any
from langchain_core.tools import tool

from app.modules.ats.schemas import ParsedResumeData, JobDescriptionData
from app.modules.ats.service import ats_score

@tool
def ats_score_tool(cv: Dict[str, Any], jd: Dict[str, Any]) -> Dict[str, float]:
    cv_obj = ParsedResumeData(**cv)
    jd_obj = JobDescriptionData(**jd)
    return ats_score(cv_obj, jd_obj)
