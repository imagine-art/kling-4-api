"""Kling 4 through the ImagineArt API: start frame (imagineart-2.0), then image-to-video (kling-4.0-frames).

pip install requests, set IMAGINE_API_KEY, then: python examples/python.py
"""
import os
import sys
import time

import requests

API = "https://api.imagine.art/v1"
KEY = os.environ.get("IMAGINE_API_KEY") or sys.exit("Set IMAGINE_API_KEY (see .env.example)")
HEADERS = {"Authorization": f"Bearer {KEY}"}

FRAME_PROMPT = "Real 35mm stunt-film still, shoulder-height camera a few metres behind a young runner in his early 20s wearing a plain grey hoodie, black track pants and worn trainers, running across a flat gravel rooftop at dawn toward a low waist-high metal railing at the roof's edge. Directly beyond the railing, clearly visible, is the flat roof of the next building at exactly the same height, separated by a narrow gap about two metres wide, its gravel surface and a low parapet in plain view, so the jump is short and believable. Soft blue dawn light, pale sky, the rest of the city low and softly out of focus far behind. Kodak Vision3 250D grain, muted true-to-life colour, real fabric, correct anatomy. No text, no signs, no logos, no watermarks, no CGI sheen, no HDR."
VIDEO_PROMPT = "Parkour at dawn. A young runner in a grey hoodie sprints across the gravel rooftop, vaults the railing with both hands and drops a short distance onto the next roof, landing on his feet and rolling forward, camera chasing behind at shoulder height. Real stunt-film look, real weight and momentum, city in soft blue dawn light, correct anatomy, no text. Sound: footsteps on gravel, breath, wind, the landing."


def generate(kind, body):
    r = requests.post(f"{API}/{kind}/generate", json=body, headers=HEADERS, timeout=60)
    r.raise_for_status()
    gen_id = r.json()["data"]["id"]
    while True:
        s = requests.get(f"{API}/generations/{gen_id}/status", headers=HEADERS, timeout=60)
        s.raise_for_status()
        data = s.json()["data"]
        if data["status"] == "completed":
            return data
        if data["status"] == "failed":
            sys.exit(f"generation {gen_id} failed")
        time.sleep(5)


frame = generate("image", {"model": "imagineart-2.0", "input": {"prompt": FRAME_PROMPT, "aspect_ratio": "16:9"}})
frame_url = frame["images"][0]["url"]
print("start frame:", frame_url)

clip = generate("video", {"model": "kling-4.0-frames", "input": {"image_url": frame_url, "prompt": VIDEO_PROMPT, "duration": "5", "resolution": "720p"}})
print("video:", clip["videos"][0]["url"])
