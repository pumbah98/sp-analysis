import requests
import base64
import pandas as pd
import time

class SpotifyClient:
    def __init__(self, client_id: str, client_secret: str):
        self.client_id = client_id
        self.client_secret = client_secret
        self.token = self._get_token()

    def _get_token(self) -> str:
        creds = base64.b64encode(f"{self.client_id}:{self.client_secret}".encode()).decode()
        r = requests.post(
            "https://accounts.spotify.com/api/token",
            headers={"Authorization": f"Basic {creds}"},
            data={"grant_type": "client_credentials"}
        )
        return r.json()["access_token"]

    def _headers(self):
        return {"Authorization": f"Bearer {self.token}"}

    def get_playlist_tracks(self, playlist_id: str) -> list:
        url = f"https://api.spotify.com/v1/playlists/{playlist_id}/tracks"
        tracks = []
        while url:
            r = requests.get(url, headers=self._headers()).json()
            tracks += r["items"]
            url = r.get("next")
        return tracks

    def get_audio_features(self, track_ids: list) -> pd.DataFrame:
        features = []
        # API accetta max 100 id per volta
        for i in range(0, len(track_ids), 100):
            batch = track_ids[i:i+100]
            r = requests.get(
                "https://api.spotify.com/v1/audio-features",
                headers=self._headers(),
                params={"ids": ",".join(batch)}
            ).json()
            features += r["audio_features"]
            time.sleep(0.5)
        return pd.DataFrame([f for f in features if f])
