CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS chunks (
    id          BIGSERIAL PRIMARY KEY,
    source_id   TEXT        NOT NULL,
    chunk_index INTEGER     NOT NULL,
    tour_debut  INTEGER     NOT NULL,
    tour_fin    INTEGER     NOT NULL,
    locuteurs   TEXT[]      NOT NULL DEFAULT '{}',
    texte       TEXT        NOT NULL,
    embedding   vector(384) NOT NULL,
    UNIQUE (source_id, chunk_index)
);