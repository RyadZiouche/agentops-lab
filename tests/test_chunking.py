import pytest

from app.chunking import chunk_segments
from app.segment import Segment


def _segments(longueurs, locuteurs=None):
    """Segments de test avec des mots uniques (m0, m1, ...) numérotés d'un bout à l'autre."""
    segs, n = [], 0
    for i, longueur in enumerate(longueurs):
        texte = " ".join(f"m{n + k}" for k in range(longueur))
        n += longueur
        locuteur = locuteurs[i] if locuteurs else None
        segs.append(Segment(texte=texte, source_id="X", position=i, locuteur=locuteur))
    return segs


def test_tours_couverts_exemple_10_80_25():
    chunks = chunk_segments(_segments([10, 80, 25]), taille=50, overlap=10)
    assert [(c.tour_debut, c.tour_fin) for c in chunks] == [(0, 1), (1, 1), (1, 2)]


def test_tailles_et_overlap():
    chunks = chunk_segments(_segments([10, 80, 25]), taille=50, overlap=10)
    assert [len(c.texte.split()) for c in chunks] == [50, 50, 35]
    assert chunks[0].texte.split()[-10:] == chunks[1].texte.split()[:10]


def test_pas_de_chunk_final_fait_uniquement_d_overlap():
    chunks = chunk_segments(_segments([90]), taille=50, overlap=10)
    assert len(chunks) == 2


def test_locuteurs_dans_l_ordre_sans_doublon():
    segs = _segments([10, 80, 25], locuteurs=["Alice", "Bob", "Alice"])
    chunks = chunk_segments(segs, taille=50, overlap=10)
    assert [c.locuteurs for c in chunks] == [("Alice", "Bob"), ("Bob",), ("Bob", "Alice")]


def test_sans_locuteur():
    chunks = chunk_segments(_segments([20]), taille=50, overlap=10)
    assert chunks[0].locuteurs == ()


def test_overlap_trop_grand():
    with pytest.raises(ValueError):
        chunk_segments(_segments([20]), taille=10, overlap=10)


def test_liste_vide():
    assert chunk_segments([]) == []