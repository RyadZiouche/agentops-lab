from dataclasses import dataclass
from app.segment import Segment


@dataclass(frozen=True)
class Chunk:
    # Champs obligatoires
    texte: str
    source_id: str
    tour_debut: int
    tour_fin: int
    # Champ optionnel : locuteurs dans l'ordre, sans doublon
    locuteurs: tuple[str, ...] = ()

from app.segment import Segment


def _mots(segments: list[Segment]) -> list[tuple[str, int, str | None]]:
    """Un triplet (mot, position du segment, locuteur) par mot."""
    return [(mot, s.position, s.locuteur) for s in segments for mot in s.texte.split()]


def chunk_segments(segments: list[Segment], taille: int = 300, overlap: int = 50) -> list[Chunk]:
    if overlap >= taille:
        raise ValueError("overlap doit être inférieur à taille")
    if not segments:
        return []

    mots = _mots(segments)
    source_id = segments[0].source_id
    pas = taille - overlap
    chunks = []
    debut = 0
    while debut < len(mots):
        fenetre = mots[debut:debut + taille]
        chunks.append(Chunk(
            texte=" ".join(m for m, _, _ in fenetre),
            source_id=source_id,
            tour_debut=fenetre[0][1],
            tour_fin=fenetre[-1][1],
            locuteurs=tuple(dict.fromkeys(l for _, _, l in fenetre if l is not None)),
        ))
        if debut + taille >= len(mots):
            break
        debut += pas
    return chunks