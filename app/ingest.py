import os
from pathlib import Path

from app.chunking import chunk_segments
from app.embeddings import Embedder, FakeEmbedder
from app.loaders.qmsum import load_qmsum
from app.store import connexion, enregistrer_chunks


def ingerer(chemin: Path, embedder: Embedder, conn, taille: int = 200, overlap: int = 40) -> int:
    """Indexe un fichier QMSum. Renvoie le nombre de chunks enregistrés."""
    segments = load_qmsum(chemin)
    chunks = chunk_segments(segments, taille=taille, overlap=overlap)
    vecteurs = embedder.embed_passages([c.texte for c in chunks])
    enregistrer_chunks(conn, chunks, vecteurs)
    return len(chunks)


def creer_embedder() -> Embedder:
    nom = os.environ.get("EMBEDDER", "fake")
    if nom == "fastembed":
        return FakeEmbedder()
    raise ValueError(f"EMBEDDER inconnu : {nom}")


def main() -> None:
    conn = connexion()
    embedder = creer_embedder()
    for chemin in sorted(Path("data/raw/qmsum").glob("*.json")):
        n = ingerer(chemin, embedder, conn)
        print(f"{chemin.stem} : {n} chunks")


if __name__ == "__main__":
    main()