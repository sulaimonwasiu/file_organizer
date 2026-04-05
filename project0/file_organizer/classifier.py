from pathlib import Path
from sentence_transformers import SentenceTransformer, util

from file_organizer.utils import extract_text

# Load once
model = SentenceTransformer("all-MiniLM-L6-v2")

CATEGORIES = {
    "MachineLearning": """
    machine learning artificial intelligence deep learning neural networks
    transformers attention model training dataset supervised unsupervised
    reinforcement learning computer vision NLP diffusion models LLM agent
    """,

    "PowerSystems": """
    power systems electrical grid transmission distribution load flow
    smart grid stability renewable energy voltage control probability statistics
    """,

    "Finance": """
    finance economics stock market portfolio risk investment bonds
    derivatives financial modeling quantitative analysis trading banking macroeconomics microeconomics
    """,

    "ControlSystems": """
    control systems PID feedback stability state space dynamics
    controllers robotics automation model predictive control adaptive control nonlinear control
    """
}

category_embeddings = {
    key: model.encode(desc, convert_to_tensor=True)
    for key, desc in CATEGORIES.items()
}


def classify_text(text):
    if not text.strip():
        return "Others"

    text_embedding = model.encode(text[:1000], convert_to_tensor=True)

    best_category = "Others"
    best_score = 0

    for category, emb in category_embeddings.items():
        score = util.cos_sim(text_embedding, emb).item()
        if score > best_score:
            best_score = score
            best_category = category

    if best_score < 0.3:
        return "Others"

    return best_category


def classify_file(file_path: Path | str):
    if not isinstance(file_path, Path):
        file_path = Path(file_path)

    text = extract_text(file_path)
    return classify_text(text)
