import requests
import json

class BufferPoster:
    def __init__(self, access_token: str):
        self.access_token = access_token
        self.base_url = "https://api.bufferapp.com/1"

    def get_profiles(self):
        url = f"{self.base_url}/profiles.json?access_token={self.access_token}"
        response = requests.get(url)
        return response.json()

    def create_update(self, profile_id: str, text: str, scheduled_at: int = None):
        url = f"{self.base_url}/updates/create.json"
        data = {
            "text": text,
            "profile_ids[]": [profile_id],
            "access_token": self.access_token
        }
        if scheduled_at:
            data["scheduled_at"] = scheduled_at
        
        response = requests.post(url, data=data)
        return response.json()

if __name__ == "__main__":
    # poster = BufferPoster(access_token="YOUR_BUFFER_ACCESS_TOKEN")
    # print(poster.get_profiles())
    pass
