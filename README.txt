# 🎵 Spotify Data Pipeline with PostgreSQL

## Overview
This project demonstrates an **ETL pipeline** that extracts real-world data from the **Spotify Web API**, transforms it into a structured format, and loads it into a **PostgreSQL database**.  
It models the relationship between **Artists → Albums → Tracks**, allowing exploration of music insights such as artist popularity, track trends, and album releases.


## Database Schema
```sql
--> Artists
CREATE TABLE IF NOT EXISTS artists (
  artist_id TEXT PRIMARY KEY,
  name TEXT,
  followers BIGINT,
  popularity INT,
  genres JSONB
);

--> Albums
CREATE TABLE IF NOT EXISTS albums (
  album_id TEXT PRIMARY KEY,
  artist_id TEXT REFERENCES artists(artist_id),
  name TEXT,
  release_date DATE,
  total_tracks INT,
  album_type TEXT
);

--? Tracks
CREATE TABLE IF NOT EXISTS tracks (
  track_id TEXT PRIMARY KEY,
  album_id TEXT REFERENCES albums(album_id),
  name TEXT,
  duration_ms INT,
  popularity INT,
  explicit BOOLEAN
);

--> Indexes
CREATE INDEX IF NOT EXISTS idx_tracks_popularity ON tracks (popularity);
CREATE INDEX IF NOT EXISTS idx_artists_followers ON artists (followers);

##Schema Diagram
artists --> Albums --> Tracks 

##ETL Pipeline 
[Spotify API] -> [Python Scripts] -> [PostgreSQL Database]
