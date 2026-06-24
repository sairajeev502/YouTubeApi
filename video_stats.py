import requests

API_KEY ="AIzaSyDnDbEk14zp7DuPwEyfrczVPvw0DqiQQ14"
CHANNEL_HANDEL = "venkatasairajeevsami"

url =f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={CHANNEL_HANDEL}&key={API_KEY}"

response = requests.get(url)
print(response)
