from sentence_transformers import SentenceTransformer, util
import pandas as pd

model = SentenceTransformer('all-MiniLM-L6-v2')

def match_jobs(resume_text, job_df):
    resume_embedding = model.encode(resume_text, convert_to_tensor=True)
    
    scores = []
    for desc in job_df["Description"]:
        job_embedding = model.encode(desc, convert_to_tensor=True)
        similarity = util.cos_sim(resume_embedding, job_embedding).item()
        scores.append(similarity)

    job_df["Similarity"] = scores
    return job_df.sort_values(by="Similarity", ascending=False)
