from app.embeddings import FakeEmbedder


def test_meme_texte_meme_vecteur():
    e = FakeEmbedder()
    assert e.embed_question("budget") == e.embed_question("budget")


def test_textes_differents_vecteurs_differents():
    a, b = FakeEmbedder().embed_passages(["budget", "télécommande"])
    assert a != b


def test_dimension():
    e = FakeEmbedder()
    vecteurs = e.embed_passages(["a", "b", "c"])
    assert len(vecteurs) == 3
    assert all(len(v) == 384 for v in vecteurs)