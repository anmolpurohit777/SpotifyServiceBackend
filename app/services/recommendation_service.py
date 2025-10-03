import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from app.utils.emotion_mapping import EMOTION_GENRE_MAP
import os
import base64
from requests import post
import json
from dotenv import load_dotenv
load_dotenv()

# print("SPOTIFY_CLIENT_ID:", os.getenv("SPOTIFY_CLIENT_ID"))
# print("SPOTIFY_CLIENT_SECRET:", os.getenv("SPOTIFY_CLIENT_SECRET"))

sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id=os.getenv("SPOTIFY_CLIENT_ID"),
    client_secret=os.getenv("SPOTIFY_CLIENT_SECRET")
))

def get_token():
    auth_string = os.getenv("SPOTIFY_CLIENT_ID") + ":" + os.getenv("SPOTIFY_CLIENT_SECRET")
    auth_bytes = auth_string.encode("utf-8")
    auth_base64 = str(base64.b64encode(auth_bytes), "utf-8")

    url = "https://accounts.spotify.com/api/token"
    headers = {
        "Authorization": "Basic " + auth_base64,
        "Content-Type": "application/x-www-form-urlencoded"
    }

    data = {"grant_type": "client_credentials"}
    result = post(url, headers=headers, data=data)
    try:
        json_result = result.json()
    except Exception:
        raise Exception(f"Invalid response: {result.text}")

    if "access_token" not in json_result:
        raise Exception(f"Failed to get token: {json_result}")

    return json_result["access_token"]

token = get_token()
print(token)

def recommend_songs(emotion: str):
    genre = EMOTION_GENRE_MAP.get(emotion.lower(), "pop")
    results = sp.search(q=genre, type="track", limit=5)
    songs = []
    for track in results["tracks"]["items"]:
        songs.append({
            "name": track["name"],
            "artist": track["artists"][0]["name"],
            "url": track["external_urls"]["spotify"]
        })
    return {"emotion": emotion, "genre": genre, "songs": songs}

# app/services/recommendation_service.py (or wherever you placed it)
# . venv/Scripts/activate
# uvicorn app.main:app --reload 
# http://127.0.0.1:8000/recommend?emotion=happy

# def recommend_songs(emotion: str):
#     # Mock emotion-to-genre mapping
#     emotion_genre_map = {
#         "happy": "pop",
#         "sad": "acoustic",
#         "angry": "rock",
#         "relaxed": "jazz"
#     }

#     genre = emotion_genre_map.get(emotion.lower(), "pop")

#     # Mock static song data
#     mock_songs = {
#         "pop": [
#             {"name": "Happy Vibes", "artist": "The Joys", "url": "https://open.spotify.com/track/mock1"},
#             {"name": "Shiny Day", "artist": "Bright Tunes", "url": "https://open.spotify.com/track/mock2"},
#         ],
#         "acoustic": [
#             {"name": "Lonely Strings", "artist": "Acoustic Soul", "url": "https://open.spotify.com/track/mock3"},
#             {"name": "Tearful Guitar", "artist": "Sad Strings", "url": "https://open.spotify.com/track/mock4"},
#         ],
#         "rock": [
#             {"name": "Rage On", "artist": "The Rockers", "url": "https://open.spotify.com/track/mock5"},
#             {"name": "Fire Inside", "artist": "Angry Beats", "url": "https://open.spotify.com/track/mock6"},
#         ],
#         "jazz": [
#             {"name": "Smooth Nights", "artist": "Jazz Trio", "url": "https://open.spotify.com/track/mock7"},
#             {"name": "Chill Flow", "artist": "Cool Jazz", "url": "https://open.spotify.com/track/mock8"},
#         ],
#     }

#     songs = mock_songs.get(genre, mock_songs["pop"])

#     return {"emotion": emotion, "genre": genre, "songs": songs}
