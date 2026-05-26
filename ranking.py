from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')


def rank_resumes(job_description, resumes):
    documents = [job_description] + resumes

    embeddings = model.encode(documents)

    jd_embedding = embeddings[0]
    resume_embeddings = embeddings[1:]

    scores = cosine_similarity(
        [jd_embedding],
        resume_embeddings
    )[0]

    ranked_candidates = []

    for idx, score in enumerate(scores):
        ranked_candidates.append({
            "candidate_id": idx + 1,
            "score": round(float(score) * 100, 2)
        })

    ranked_candidates = sorted(
        ranked_candidates,
        key=lambda x: x["score"],
        reverse=True
    )

    return ranked_candidates