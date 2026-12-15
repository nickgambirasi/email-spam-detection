from pathlib import Path
import pickle

OBJECT_DIR = Path(__file__).parent / "objects"

with open(OBJECT_DIR / "model.pickle", "rb") as f:
    model = pickle.load(f)

with open(OBJECT_DIR / "vectorizer.pickle", "rb") as f:
    vectorizer = pickle.load(f)