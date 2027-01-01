"""Runs the three examples against a local stand-in for the ImagineArt API: no key, no credits.

python3 -m unittest discover -s tests
Needs requests for python.py, curl and jq for curl.sh, and for node.mjs: npm i --no-save @imagineartofficial/sdk
"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMAGE, VIDEO = "https://cdn.test/frame.jpg", "https://cdn.test/clip.mp4"


class Api(ThreadingHTTPServer):
    """Completes every generation at once, after any scripted answers: (code, body), or None to hang up."""

    def __init__(self):
        super().__init__(("127.0.0.1", 0), Handler)
        self.posts, self.checks, self.post_answers, self.check_answers = [], [], [], []


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def answer(self, scripted, data):
        reply = scripted.pop(0) if scripted else (200, {"status": "success", "data": data})
        if reply is None:
            self.close_connection = True
            return
        raw = json.dumps(reply[1]).encode()
        self.send_response(reply[0])
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.posts.append((self.path, body))
        self.answer(self.server.post_answers, {"id": self.path.split("/")[1] + "-1", "status": "pending"})

    def do_GET(self):
        gen_id = self.path.split("/")[2]
        self.server.checks.append(gen_id)
        output = {"videos": [{"url": VIDEO}]} if gen_id.startswith("video") else {"images": [{"url": IMAGE}]}
        self.answer(self.server.check_answers, {"id": gen_id, "status": "completed", **output})


def status(name):
    return 200, {"status": "success", "data": {"status": name}}


class Example:
    command = ()

    def setUp(self):
        self.api = Api()
        threading.Thread(target=self.api.serve_forever, daemon=True).start()
        self.addCleanup(self.api.server_close)
        self.addCleanup(self.api.shutdown)

    def run_example(self, *args, code=0, timeout="30"):
        env = {**os.environ, "IMAGINE_API_KEY": "test", "IMAGINE_BASE_URL": f"http://127.0.0.1:{self.api.server_port}",
               "IMAGINE_TIMEOUT": timeout, "IMAGINE_POLL_INTERVAL": "1", "NO_PROXY": "127.0.0.1", "no_proxy": "127.0.0.1"}
        result = subprocess.run([*self.command, *args], cwd=ROOT, env=env, capture_output=True, text=True, timeout=60)
        self.assertEqual(result.returncode != 0, code != 0, result.stdout + result.stderr)
        return result

    def test_animates_the_frame_it_made_and_prints_both_ids(self):
        result = self.run_example()
        self.assertIn(VIDEO, result.stdout)
        self.assertIn("image generation: image-1", result.stderr)
        self.assertIn("video generation: video-1", result.stderr)
        (image_path, _), (video_path, video) = self.api.posts
        self.assertEqual((image_path, video_path), ("/image/generate", "/video/generate"))
        self.assertEqual(video["model"], "kling-4.0-frames")
        self.assertEqual(video["input"]["image_url"], IMAGE)

    def test_picks_up_an_existing_job_without_starting_one(self):
        for gen_id, url in (("video-7", VIDEO), ("image-7", IMAGE)):
            self.assertEqual(self.run_example(gen_id).stdout.strip(), url)
        self.assertEqual(self.api.posts, [])
        self.assertEqual(self.api.checks, ["video-7", "image-7"])

    def test_failed_generation_is_an_error(self):
        self.api.check_answers = [status("failed")]
        self.assertIn("image-1 failed", self.run_example(code=1).stderr)
        self.assertEqual(len(self.api.posts), 1)


class OwnPolling(Example):
    """What python.py and curl.sh do themselves. In node.mjs the SDK does it."""

    def test_a_bad_check_does_not_lose_the_job(self):
        self.api.check_answers = [(503, {}), None, (429, {"message": "slow down"}), status("processing")]
        result = self.run_example("video-7")
        self.assertEqual(result.stdout.strip(), VIDEO)
        self.assertIn("slow down", result.stderr)

    def test_stops_waiting_and_says_how_to_go_on(self):
        self.api.check_answers = [status("processing")] * 20
        result = self.run_example(code=1, timeout="2")
        self.assertRegex(result.stderr, r"Pick it up with: .* image-1")
        self.assertLess(len(self.api.checks), 5)

    def test_refused_check_stops_at_once(self):
        self.api.check_answers = [(401, {"message": "bad key"})]
        self.assertIn("HTTP 401", self.run_example(code=1).stderr)
        self.assertEqual(len(self.api.checks), 1)

    def test_paid_request_is_never_sent_twice(self):
        for answer, message in (((402, {"message": "out of credits"}), "out of credits"), ((500, {}), "HTTP 500"),
                                (None, "may have started")):
            with self.subTest(message):
                self.api.posts.clear()
                self.api.post_answers = [answer]
                self.assertIn(message, self.run_example(code=1).stderr)
                self.assertEqual((len(self.api.posts), self.api.checks), (1, []))


@unittest.skipUnless(importlib.util.find_spec("requests"), "needs requests")
class Python(OwnPolling, unittest.TestCase):
    command = (sys.executable, "examples/python.py")


@unittest.skipUnless(shutil.which("bash") and shutil.which("curl") and shutil.which("jq"), "needs bash, curl and jq")
class Curl(OwnPolling, unittest.TestCase):
    command = ("bash", "examples/curl.sh")


@unittest.skipUnless(shutil.which("node") and (ROOT / "node_modules/@imagineartofficial/sdk").is_dir(), "needs the SDK")
class Node(Example, unittest.TestCase):
    command = ("node", "examples/node.mjs")


if __name__ == "__main__":
    unittest.main()
