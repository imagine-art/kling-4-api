"""Kling 4 through the ImagineArt API: start frame (imagineart-2.0), then image-to-video (kling-4.0-frames).

pip install requests, set IMAGINE_API_KEY, then: python examples/python.py

Each generation's id is printed as soon as it starts. If the script stops before the clip is ready, pick the
same job up again, without paying for a new one: python examples/python.py GENERATION_ID

Optional: IMAGINE_TIMEOUT, seconds to wait for each generation (default 900); IMAGINE_POLL_INTERVAL, seconds
between checks (default 5); IMAGINE_BASE_URL, another server, for tests.
"""
import os
import sys
import time

import requests

API = os.environ.get("IMAGINE_BASE_URL") or "https://api.imagine.art/v1"
TIMEOUT = float(os.environ.get("IMAGINE_TIMEOUT") or 900)
INTERVAL = float(os.environ.get("IMAGINE_POLL_INTERVAL") or 5)
KEY = os.environ.get("IMAGINE_API_KEY") or sys.exit("Set IMAGINE_API_KEY (see .env.example)")
HEADERS = {"Authorization": f"Bearer {KEY}"}

FRAME_PROMPT = "Real 35mm stunt-film still, shoulder-height camera a few metres behind a young runner in his early 20s wearing a plain grey hoodie, black track pants and worn trainers, running across a flat gravel rooftop at dawn toward a low waist-high metal railing at the roof's edge. Directly beyond the railing, clearly visible, is the flat roof of the next building at exactly the same height, separated by a narrow gap about two metres wide, its gravel surface and a low parapet in plain view, so the jump is short and believable. Soft blue dawn light, pale sky, the rest of the city low and softly out of focus far behind. Kodak Vision3 250D grain, muted true-to-life colour, real fabric, correct anatomy. No text, no signs, no logos, no watermarks, no CGI sheen, no HDR."
VIDEO_PROMPT = "Parkour at dawn. A young runner in a grey hoodie sprints across the gravel rooftop, vaults the railing with both hands and drops a short distance onto the next roof, landing on his feet and rolling forward, camera chasing behind at shoulder height. Real stunt-film look, real weight and momentum, city in soft blue dawn light, correct anatomy, no text. Sound: footsteps on gravel, breath, wind, the landing."


def explain(response):
    """The status code with the API's own message, such as being out of credits."""
    try:
        body = response.json()
        return f"HTTP {response.status_code}: {body.get('message') or body.get('error') or response.reason}"
    except (ValueError, AttributeError):
        return f"HTTP {response.status_code}: {response.reason}"


def start(kind, body):
    """Starts a generation and returns its id. Never sent twice: a lost answer may still be a paid job."""
    try:
        r = requests.post(f"{API}/{kind}/generate", json=body, headers=HEADERS, timeout=60)
    except requests.RequestException as error:
        sys.exit(f"No answer to the {kind} request, so it may have started. Check your history before "
                 f"running this again. ({error})")
    if not r.ok:
        sys.exit(f"The {kind} request was refused. {explain(r)}")
    gen_id = r.json()["data"]["id"]
    print(f"{kind} generation: {gen_id}", file=sys.stderr)
    return gen_id


def wait_for(gen_id):
    """Checks until the generation is ready. A dropped connection, 429 or 5xx is not the end of the job."""
    deadline = time.monotonic() + TIMEOUT
    while True:
        try:
            r = requests.get(f"{API}/generations/{gen_id}/status", headers=HEADERS, timeout=30)
        except requests.RequestException as error:
            problem = error
        else:
            if r.ok:
                problem = None
                data = r.json()["data"]
                if data["status"] == "completed":
                    return data
                if data["status"] == "failed":
                    sys.exit(f"generation {gen_id} failed")
            elif r.status_code == 429 or r.status_code >= 500:
                problem = explain(r)
            else:
                sys.exit(f"Could not check generation {gen_id}. {explain(r)}")
        if problem:
            print(f"Check failed, trying again. {problem}", file=sys.stderr)
        if time.monotonic() + INTERVAL > deadline:
            sys.exit(f"Not ready after {TIMEOUT:g} s, but it may still finish. Pick it up with: "
                     f"python examples/python.py {gen_id}")
        time.sleep(INTERVAL)


if len(sys.argv) > 1:
    done = wait_for(sys.argv[1])
    print((done.get("videos") or done["images"])[0]["url"])
    sys.exit()

frame = wait_for(start("image", {"model": "imagineart-2.0", "input": {"prompt": FRAME_PROMPT, "aspect_ratio": "16:9"}}))
frame_url = frame["images"][0]["url"]
print("start frame:", frame_url)

clip = wait_for(start("video", {"model": "kling-4.0-frames", "input": {"image_url": frame_url, "prompt": VIDEO_PROMPT, "duration": "5", "resolution": "720p"}}))
print("video:", clip["videos"][0]["url"])
