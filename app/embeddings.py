from typing import Protocol
import random


class Embedder(Protocol):
    dimension: int

    def embed_passages(self, textes: list[str]) -> list[list[float]]: ...

    def embed_question(self, question: str) -> list[float]: ...



class FakeEmbedder:
    """Faux modèle pour les tests : déterministe, sans téléchargement."""

    dimension = 384

    def _vecteur(self, texte: str) -> list[float]:
        rng = random.Random(texte)
        return [rng.random() for _ in range(self.dimension)]

    def embed_passages(self, textes: list[str]) -> list[list[float]]:
        return [self._vecteur(t) for t in textes]

    def embed_question(self, question: str) -> list[float]:
        return self._vecteur(question)