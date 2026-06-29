"""
Skill requirements per role.
Used by Skill Gap Analyzer and Internship Recommender.
"""

ROLES = {
    "Data Analyst": {
        "core_skills": ["SQL", "Excel", "Python", "Statistics"],
        "tools": ["Power BI", "Tableau", "Google Sheets", "Looker"],
        "concepts": ["Data Cleaning", "EDA", "Data Visualization", "Reporting"],
        "salary_range": "₹3–8 LPA (India) / $55k–$85k (US)",
        "top_platforms": ["Kaggle", "Mode Analytics", "Metabase"],
    },
    "AIML Engineer": {
        "core_skills": ["Python", "Machine Learning", "Deep Learning", "Mathematics"],
        "tools": ["TensorFlow", "PyTorch", "Scikit-learn", "Keras", "MLflow"],
        "concepts": ["Supervised Learning", "Neural Networks", "Feature Engineering", "Model Deployment"],
        "salary_range": "₹6–18 LPA (India) / $90k–$140k (US)",
        "top_platforms": ["Hugging Face", "Weights & Biases", "Colab"],
    },
    "Data Scientist": {
        "core_skills": ["Python", "R", "Statistics", "Machine Learning", "SQL"],
        "tools": ["Pandas", "NumPy", "Matplotlib", "Seaborn", "Jupyter"],
        "concepts": ["Hypothesis Testing", "A/B Testing", "Predictive Modeling", "Storytelling"],
        "salary_range": "₹7–20 LPA (India) / $100k–$150k (US)",
        "top_platforms": ["Kaggle", "DrivenData", "Zindi"],
    },
    "GenAI Engineer": {
        "core_skills": ["Python", "LLMs", "Prompt Engineering", "RAG", "Vector Databases"],
        "tools": ["LangChain", "LlamaIndex", "OpenAI API", "Gemini API", "Pinecone", "FAISS"],
        "concepts": ["Fine-tuning", "Embeddings", "Agent Design", "Function Calling"],
        "salary_range": "₹10–30 LPA (India) / $120k–$200k (US)",
        "top_platforms": ["Hugging Face", "Replicate", "Vercel AI SDK"],
    },
}
