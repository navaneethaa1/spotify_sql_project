import spotipy 
from spotipy.oauth2 import SpotifyClientCredentials 
import psycopg2 
import json 
from db_config import get_connections
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id = "b7ea9424dddd4356a7f75208e5aacb7c",
    client_secret = "35b55506ec204c39b9cb12b2430ef3d6"
    ))
conn = get_connections()
cur = conn.cursor()
cur.execute("SELECT album_id, name FROM albums;")
albums = cur.fetchall()
for album_id, album_name in albums:
    results = sp.album_tracks(album_id = album_id, limit = 10)
    for track in results['items']:
        cur.execute(""" 
                    INSERT INTO tracks (track_id, name, duration_ms, popularity, album_id) VALUES (%s, %s, %s, %s, %s) ON CONFLICT (track_id) DO NOTHING """,(
                        track['id'],
                        track['name'],
                        track['duration_ms'],
                        track.get('popularity', 0),
                        album_id 
                    ))
        print(f"Track inserted from {album_name} : {track['name']}")
conn.commit()
cur.close()
conn.close()