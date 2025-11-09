import requests
import json
import os
from dotenv import load_dotenv
load_dotenv(dotenv_path="./.env")


''' get key values from .env file '''
API_KEY = os.getenv("API_KEY")
CHANNEL_HANDLE = os.getenv("CHANNEL_HANDLE")

def get_playlist_id():
    try:
        BASE_URL = f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={CHANNEL_HANDLE}&key={API_KEY}"
        response = requests.get(BASE_URL)
        
        response.raise_for_status()
        
        data = response.json()
        
        channel_items = data["items"][0]
        channel_playlistid = channel_items["contentDetails"]["relatedPlaylists"]["uploads"]
        print(channel_playlistid)
        return channel_playlistid
    
    except requests.exceptions.RequestException as e:
        raise e

if __name__ == "__main__":
    get_playlist_id()



