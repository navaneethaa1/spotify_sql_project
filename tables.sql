CREATE TABLE IF NOT EXISTS artists (
artist_id VARCHAR(50) PRIMARY KEY,
name TEXT,
followers BIGINT,
popularity INT,
genres TEXT
);
CREATE TABLE albums (
album_id TEXT PRIMARY KEY,
name TEXT NOT NULL,
release_date DATE,
total_tracks INT,
album_type TEXT
);
CREATE TABLE tracks (
track_id TEXT PRIMARY KEY,
name TEXT NOT NULL,
album_id TEXT REFERENCES albums(album_id),
duration_ms INT,
popularity INT,
explicit BOOLEAN,
release_date DATE
);
CREATE TABLE track_artists(
track_id TEXT REFERENCES tracks(track_id),
artist_id TEXT REFERENCES artists(artist_id),
position INT,
PRIMARY KEY (track_id, artist_id)
);
CREATE TABLE audio_features (
track_id TEXT PRIMARY KEY REFERENCES tracks(track_id),
danceability REAL,
energy REAL,
key INT,
loudness REAL,
mode INT,
speechiness REAL,
acousticness REAL,
instrumentalness REAL,
liveness REAL,
valence REAL,
tempo REAL,
time_signature INT
);
CREATE INDEX idx_tracks_popularity ON tracks (popularity);
CREATE INDEX idx_tracks_release_date ON tracks (release_date);
CREATE INDEX idx_artists_followers ON artists (followers);
