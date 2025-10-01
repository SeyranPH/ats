from typing import List, Dict
import numpy as np
from sentence_transformers import SentenceTransformer, util

from app.modules.ats.schemas import ParsedResumeData, JobDescriptionData

_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


# --- Helpers ---
def embed_texts(texts: List[str]) -> np.ndarray:
    if not texts:
        return np.zeros((1, _model.get_sentence_embedding_dimension()))
    return _model.encode(texts, convert_to_tensor=True)


def average_embedding(embeddings: np.ndarray) -> np.ndarray:
    if embeddings.shape[0] == 0:
        return np.zeros((1, embeddings.shape[1]))
    return embeddings.mean(dim=0, keepdim=True)


def cosine_similarity(vec1, vec2) -> float:
    return float(util.cos_sim(vec1, vec2).item())


def normalize_terms(terms: List[str]) -> set:
    return {t.strip().lower() for t in terms if t.strip()}

def dense_score(arr1: List[str], arr2: List[str]) -> float:
    return cosine_similarity(average_embedding(embed_texts(arr1)), average_embedding(embed_texts(arr2)))

def sparse_score(arr1: List[str], arr2: List[str]) -> float:
    arr1_set = normalize_terms(arr1)
    arr2_set = normalize_terms(arr2)
    if not arr2_set:
        return 0.0
    return len(arr1_set & arr2_set) / len(arr2_set)

def ats_score(
    cv: ParsedResumeData,
    jd: JobDescriptionData,
    weights: Dict[str, float] = None,
    dense_weight: float = 0.7,
    sparse_weight: float = 0.3,
) -> Dict[str, float]:
    if not weights:
        weights = {"summary": 0.2, "experience": 0.4, "education": 0.2, "skills": 0.2}
    if sum(weights.values()) != 1:
        raise ValueError("Weights must add to 1")

    summary_score = dense_score(
      [cv.summary or ""],
      [jd.description or ""]
    )

    experience_score = dense_score(
        [exp.description or "" for exp in cv.experience],
        jd.responsibilities or [],
    )

    education_score = dense_score(
        [edu.degree or "" for edu in cv.education],
        jd.requirements or [],
    )

    dense_skill_score = dense_score(
        cv.skills,
        jd.skills,
    )
    sparse_skill_score = sparse_score(cv.skills, jd.skills)
    skills_score = dense_weight * dense_skill_score + sparse_weight * sparse_skill_score

    scores = {
        "summary": summary_score,
        "experience": experience_score,
        "education": education_score,
        "skills": skills_score,
    }
    final_score = sum(scores[sec] * weights.get(sec, 0) for sec in scores)
    scores["final"] = final_score
    return final_score
