from typing import Protocol
import random

class FastEmbedEmbedder:
    """Vrai modèle d'embeddings (e5-large). Ne tourne que dans Docker :
    fastembed n'est pas installable sur Mac Intel."""

    dimension = 1024

    def __init__(self, nom_modele: str = "intfloat/multilingual-e5-large"):
        from fastembed import TextEmbedding  # import ici : absent sur le Mac

        self._modele = TextEmbedding(
            model_name=nom_modele,
            cache_dir=os.environ.get("MODELES_DIR"),
        )

    def embed_passages(self, textes: list[str]) -> list[list[float]]:
        vecteurs = self._modele.embed([f"passage: {t}" for t in textes])
        return [v.tolist() for v in vecteurs]

    def embed_question(self, question: str) -> list[float]:
        vecteurs = self._modele.embed([f"query: {question}"])
        return next(iter(vecteurs)).tolist()
class Embedder(Protocol):
    dimension: int

    def embed_passages(self, textes: list[str]) -> list[list[float]]: ...

    def embed_question(self, question: str) -> list[float]: ...



class FakeEmbedder:
    """Faux modèle pour les tests : déterministe, sans téléchargement."""

    dimension = 1024

    def _vecteur(self, texte: str) -> list[float]:
        rng = random.Random(texte)
        return [rng.random() for _ in range(self.dimension)]

    def embed_passages(self, textes: list[str]) -> list[list[float]]:
        return [self._vecteur(t) for t in textes]

    def embed_question(self, question: str) -> list[float]:
        return self._vecteur(question)