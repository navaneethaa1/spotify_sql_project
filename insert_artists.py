import spotipy 
from spotipy.oauth2 import SpotifyClientCredentials 
import psycopg2 
import json 
from db_config import get_connections
sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id = "b7ea9424dddd4356a7f75208e5aacb7c",
    client_secret = "35b55506ec204c39b9cb12b2430ef3d6"
    ))
print("Script Started....")
artist_names = [
    "Anirudh Ravichander",
    "Devi Sri Prasad",
    "A R Rahman",
    "Ilaiyaraja",
    "Thamna S",
    "GV Prakash"
]
conn = get_connections()
cur = conn.cursor()
for name in artist_names:
    results = sp.search(q = "artist:" + name, type = "artist", limit = 1)
    if results["artists"]["items"]:
        artist = results["artists"]["items"][0]
        cur.execute(""" INSERT INTO artists (artist_id, name, followers, popularity, genres) VALUES (%s, %s, %s, %s, %s) ON CONFLICT (artist_id) DO NOTHING """, (
            artist["id"],
            artist["name"],
            artist["followers"]["total"],
            artist["popularity"],
            json.dumps((artist["genres"]))
))
        print(f"Inserted: {artist['name']}")
    else:
        print(f"Artist not found: {name}")
conn.commit()
cur.close()
conn.close()
print("All artists processed!")