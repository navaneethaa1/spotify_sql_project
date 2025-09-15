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
cur.execute("SELECT artist_id, name FROM artists;")
artists = cur.fetchall()
for artist_id, artist_name in artists:
    results = sp.artist_albums(artist_id = artist_id, album_type = 'album', limit = 5)
    for album in results['items']:
        cur.execute(""" 
                    INSERT INTO albums (album_id, name, release_date, total_tracks, album_type, artist_id) VALUES (%s, %s, %s, %s, %s, %s) ON CONFLICT (album_id) DO NOTHING """,(
                        album['id'],
                        album['name'],
                        album['release_date'],
                        album['total_tracks'],
                        album['album_type'],
                        artist_id 
                    ))
        print("Album inserted for {name}:{album['name']}")
conn.commit()
cur.close()
conn.close()