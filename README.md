<sub>Last updated 2026-12-12</sub>

# Kling 4 API (Kling 4.0 API, Kling v4, kling-4.0)

**TL;DR:** Kling 4 is Kuaishou's video model for fast, physical motion. Through the ImagineArt API it animates one start image into a 3 to 30 second clip at 720p or 1080p, with sound. It costs $0.093 per second at 720p ($0.465 for a 5 s clip) and $0.141 per second at 1080p.

[![GitHub stars](https://img.shields.io/github/stars/imagine-art/kling-4-api?style=flat&label=stars)](https://github.com/imagine-art/kling-4-api) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE) [![Powered by ImagineArt](https://img.shields.io/badge/Powered_by-ImagineArt-111111)](https://platform.imagine.art/models/kling/kling-4?utm_source=github&utm_medium=repo&utm_campaign=kling-4-api&utm_content=badge)

<p align="center"><img src="./assets/hero.gif" width="800" alt="Kling 4 API example clip: parkour runner vaults a rooftop railing at dawn"></p>

<p align="center"><a href="./assets/clips/hero.mp4">▶ Watch with sound</a> · <a href="https://platform.imagine.art/models/kling/kling-4?utm_source=github&utm_medium=repo&utm_campaign=kling-4-api&utm_content=hero">Try Kling 4 on ImagineArt</a></p>

If this page saved you time, a ⭐ helps other developers find it.

## Kling 4 API price

Checked 2026-12-12 on each provider's own model page, image-to-video, US dollars.

| Clip | ImagineArt | fal | Replicate | Higgsfield | muapi |
|---|---|---|---|---|---|
| 5 s, 720p | **$0.465** | $0.785 | $0.785 | $0.63 | $0.785 |
| 10 s, 1080p | **$1.41** | $2.35 | $2.35 | $1.879 | $2.35 |

Looking for the cheapest Kling 4 API? At these list prices ImagineArt costs less than fal, Replicate, Higgsfield and muapi for every clip in the table. ImagineArt charges 31 credits per second at 720p ($0.093/s) and 47 credits per second at 1080p ($0.141/s). fal's Kling 4 landing page still says API access is coming soon, while its endpoint page lists prices. Higgsfield's 720p rate is below the other providers' list rate. "–" means not listed. [Live Kling 4 price](https://platform.imagine.art/models/kling/kling-4?utm_source=github&utm_medium=repo&utm_campaign=kling-4-api&utm_content=price).

## Same prompt, 4 models

The same start frame and the same prompt, 5 seconds on each of four video models. Sound is on in every clip.

<p align="center"><img src="./assets/compare.gif" width="800" alt="One tea-pouring prompt and start frame run on Magi 2, Kling 4, Seedance 2.5 and MiniMax H3"></p>
<p align="center"><a href="./assets/clips/compare-grid.mp4">▶ Watch all 4 with sound</a> (each model's sound plays in turn)</p>

| Model | Repo | 5 s clip on ImagineArt | Watch |
|---|---|---|---|
| Magi 2 | [imagine-art/magi-2-api](https://github.com/imagine-art/magi-2-api) | being confirmed | [clip with sound](https://github.com/imagine-art/magi-2-api/blob/main/assets/clips/compare.mp4) |
| Kling 4 | [imagine-art/kling-4-api](https://github.com/imagine-art/kling-4-api) (this page) | $0.465 (720p) | [clip with sound](https://github.com/imagine-art/kling-4-api/blob/main/assets/clips/compare.mp4) |
| Seedance 2.5 | [imagine-art/seedance-2.5-api](https://github.com/imagine-art/seedance-2.5-api) | $0.975 (720p) | [clip with sound](https://github.com/imagine-art/seedance-2.5-api/blob/main/assets/clips/compare.mp4) |
| MiniMax H3 | [imagine-art/minimax-h3-api](https://github.com/imagine-art/minimax-h3-api) | $0.165 (768p) | [clip with sound](https://github.com/imagine-art/minimax-h3-api/blob/main/assets/clips/compare.mp4) |

```text
He pours the tea slowly, steam rising through the sunlight, he sets the kettle down, looks out the window and gives a small smile. Locked-off camera. Sound: kettle pour, cup clink, birds outside, quiet room.
```

<details><summary>Start frame prompt (seedream-v5.5, 16:9)</summary>

```text
Real 35mm film still, eye-level medium shot, 40mm lens. An old man in his late 70s with white stubble, thinning white hair and a lined face, wearing a grey wool cardigan over a plain collared shirt, sits at a small worn wooden kitchen table by a window in the early morning. He holds an old steel kettle with a clearly visible dent in its side, the spout just above an empty clear glass cup on the table, about to pour; nothing is pouring yet, the glass is completely empty and dry. A thin wisp of steam rises from the kettle spout. Very low, warm golden sunrise light comes through the window at a shallow angle, long warm shadows across the table, the steam glowing in the light, a small potted plant on the sill, a simple plain kitchen behind him slightly out of focus. Kodak Portra 400 grain, muted true-to-life colour, real skin texture with pores, age spots and fine wrinkles, real wool texture, real scratches on the steel. Correct hands with five fingers each. No text, no labels, no logos, no watermarks, no CGI sheen, no HDR.
```
</details>

## Contents

- [Kling 4 examples](#kling-4-examples)
- [Quickstart (60 seconds)](#quickstart-60-seconds)
- [Kling 4 parameters](#kling-4-parameters)
- [Kling 4 prompt tips](#kling-4-prompt-tips)
- [FAQ](#faq)
- [Related projects](#related-projects)

## Kling 4 examples

Real Kling 4 clips with the exact prompts that made them. Click a clip to watch with sound, copy the prompt, or run it on ImagineArt.

### Parkour at dawn · 5 s

<a href="./assets/clips/hero.mp4"><img src="./assets/hero.gif" width="640" alt="Kling 4 example: parkour runner vaults a rooftop railing at dawn, silent preview"></a>

Video prompt (`kling-4.0-frames`, 5 s, 720p):

```text
Parkour at dawn. A young runner in a grey hoodie sprints across the gravel rooftop, vaults the railing with both hands and drops a short distance onto the next roof, landing on his feet and rolling forward, camera chasing behind at shoulder height. Real stunt-film look, real weight and momentum, city in soft blue dawn light, correct anatomy, no text. Sound: footsteps on gravel, breath, wind, the landing.
```

<details><summary>Start frame prompt (seedream-v5.5, 16:9)</summary>

```text
Real 35mm stunt-film still, shoulder-height camera a few metres behind a young runner in his early 20s wearing a plain grey hoodie, black track pants and worn trainers, running across a flat gravel rooftop at dawn toward a low waist-high metal railing at the roof's edge. Directly beyond the railing, clearly visible, is the flat roof of the next building at exactly the same height, separated by a narrow gap about two metres wide, its gravel surface and a low parapet in plain view, so the jump is short and believable. Soft blue dawn light, pale sky, the rest of the city low and softly out of focus far behind. Kodak Vision3 250D grain, muted true-to-life colour, real fabric, correct anatomy. No text, no signs, no logos, no watermarks, no CGI sheen, no HDR.
```
</details>

[Run this prompt on ImagineArt →](https://platform.imagine.art/models/kling/kling-4?utm_source=github&utm_medium=repo&utm_campaign=kling-4-api&utm_content=example-hero)

### Bike courier in the rain · 5 s

<a href="./assets/clips/action.mp4"><img src="./assets/previews/action.gif" width="640" alt="Kling 4 example: bike courier rides through rainy night traffic, silent preview"></a>

Video prompt (`kling-4.0-frames`, 5 s, 720p):

```text
A bike courier rides through rainy night traffic, weaving between the slow cars, the camera tracking alongside him from the pavement at waist height, headlights and reflections on wet asphalt. Real 35mm film look, one bicycle with two round wheels turning naturally, his legs pedalling, correct anatomy, no text. Sound: rain, tyres hissing, a car horn.
```

<details><summary>Start frame prompt (seedream-v5.5, 16:9)</summary>

```text
Real 35mm film still, documentary street photography, medium-wide side-on shot from the pavement at waist height: one bike courier in his late 20s in a dark waterproof jacket with the hood up and a plain black backpack rides one plain black city bicycle from left to right along a wet city street at night, the whole person and the whole bicycle visible, small in the frame, simple clean bicycle frame with two round wheels. Slow cars beside him with red tail lights, light rain, wet asphalt with soft reflections of street lamps. Natural motion blur in the background, rider sharp. Kodak Vision3 500T grain, muted true-to-life colour, natural street light only, correct anatomy, one bicycle only. No text, no logos, no readable number plates, no signs, no watermarks, no CGI sheen, no HDR.
```
</details>

[Run this prompt on ImagineArt →](https://platform.imagine.art/models/kling/kling-4?utm_source=github&utm_medium=repo&utm_campaign=kling-4-api&utm_content=example-action)

## Quickstart (60 seconds)

Get an API key at [platform.imagine.art](https://platform.imagine.art/?utm_source=github&utm_medium=repo&utm_campaign=kling-4-api&utm_content=quickstart), then:

```bash
export IMAGINE_API_KEY=your_key
```

`kling-4.0-frames` is image-to-video: make a start frame (any image model; here `imagineart-2.0`), then animate it.

### curl

```bash
curl -s https://api.imagine.art/v1/video/generate \
  -H "Authorization: Bearer $IMAGINE_API_KEY" -H "Content-Type: application/json" \
  -d '{"model": "kling-4.0-frames", "input": {"image_url": "https://…/start.jpg", "prompt": "the rider leans into the turn as the sun breaks through", "duration": "5", "resolution": "720p"}}'
# -> {"status":"success","data":{"id":"…"}}. Poll GET /v1/generations/<id>/status until data.status is "completed"; the clip is data.videos[0].url
```

Full loop with the start frame and polling: [`examples/curl.sh`](./examples/curl.sh).

All three examples print each generation's id as soon as it starts. If one stops before the clip is ready, pass it the id to pick the same job up again without paying for a new one: `bash examples/curl.sh GENERATION_ID` (the same for `python.py` and `node.mjs`). They wait up to 15 minutes for each generation and never send a paid request twice. To run their tests, with no key and no credits: `python3 -m unittest discover -s tests`.

### Node.js with [@imagineartofficial/sdk](https://github.com/imagine-art/imagine-js)

```js
import { Imagine } from "@imagineartofficial/sdk"; // npm i @imagineartofficial/sdk

const imagine = new Imagine(); // reads IMAGINE_API_KEY

const frame = await imagine.image.generate({
  model: "imagineart-2.0",
  input: { prompt: "a red motorcycle on a wet coastal road at dawn", aspect_ratio: "16:9" },
});

const clip = await imagine.video.generate({
  model: "kling-4.0-frames",
  input: { image_url: frame.images?.[0]?.url, prompt: "the rider leans into the turn as the sun breaks through", duration: "5", resolution: "720p" },
});

console.log(clip.videos?.[0]?.url);
```

### Kling 4 API in Python

[`examples/python.py`](./examples/python.py) uses `requests` only: `pip install requests && python examples/python.py`.

### CLI and Claude Code (sign-in, no API key)

```bash
npx imagineart video "the rider leans into the turn as the sun breaks through" --model kling-4.0 --image ./start.jpg --duration 5

claude mcp add --transport http --scope user ImagineArt https://mcp.imagine.art   # then ask Claude for a Kling 4 video
```

## Kling 4 parameters

`POST https://api.imagine.art/v1/video/generate` with `{"model": "kling-4.0-frames", "input": {…}}`. Mode: image-to-video.

| Input | Type | Required | Range | Example |
|---|---|---|---|---|
| `image_url` | string (URL) | yes | public image URL, up to 2,048 characters | `"https://…/start.jpg"` |
| `prompt` | string | no | 1 to 2,000 characters | `"Parkour at dawn. A young …"` |
| `duration` | string | no | "3" to "30" seconds | `"5"` |
| `resolution` | string | no | "720p" or "1080p" | `"720p"` |

Output is MP4 with an AAC stereo track. Live list: `GET https://api.imagine.art/v1/models/kling-4.0-frames`.

## Kling 4 prompt tips

Formula: Start image: subject + place + light. Video prompt: action + camera move + `Sound:` what you hear.

- Lead with the action and the physics (`vaults the railing with both hands and drops a short distance onto the next roof`).
- Name one camera move per clip (`camera chasing behind at shoulder height`).
- Keep text, logos and signs out of the start image: the model keeps whatever is there.
- Use 720p to try ideas, then rerun the keeper at 1080p.

Made a good Kling 4 clip? [Share the prompt](https://github.com/imagine-art/kling-4-api/issues/new?template=share-a-prompt.yml) and it may be added to the examples with credit.

## FAQ

**What is the Kling 4 API price?** 31 credits per second at 720p ($0.093/s) and 47 credits per second at 1080p ($0.141/s). 1 credit is $0.003. Comparison with other providers: [price table](#kling-4-api-price).

**Is there a free tier?** Plans and any free credits are listed on [platform.imagine.art](https://platform.imagine.art/?utm_source=github&utm_medium=repo&utm_campaign=kling-4-api&utm_content=faq-free).

**How do I call the Kling 4 API from Python?** POST JSON to `/v1/video/generate` and poll `/v1/generations/<id>/status`. [`examples/python.py`](./examples/python.py) does it with `requests` only.

**How long can a Kling 4 clip be?** 30 seconds (`duration` "3" to "30").

**Does it generate audio?** Yes. Every example clip came back with an AAC stereo track. Describe the sound in the prompt; there is no input to turn audio off.

**Can I use the videos commercially?** See ImagineArt's terms on [platform.imagine.art](https://platform.imagine.art/?utm_source=github&utm_medium=repo&utm_campaign=kling-4-api&utm_content=faq-terms).

**Kling 4 vs Seedance 2.5: which should I use?** Kling 4: 3 to 30 s, 720p or 1080p. Seedance 2.5: 4 to 30 s, 480p to 1080p, multi-shot prompts. Both made the same tea clip [above](#same-prompt-4-models); see [Seedance 2.5 API](https://github.com/imagine-art/seedance-2.5-api) for its examples.

**Is text-to-video available?** Yes: send a `prompt` and no `image_url` to `kling-4.0`. To animate an image, use `kling-4.0-frames`, as in the quickstart.

## Related projects

- [Magi 2 API](https://github.com/imagine-art/magi-2-api): long single takes with sound, 4 to 30 s.
- [Seedance 2.5 API](https://github.com/imagine-art/seedance-2.5-api): multi-shot scenes with sound in one call.
- [MiniMax H3 API](https://github.com/imagine-art/minimax-h3-api): video with stereo sound from one image.
- [ImagineArt JavaScript SDK](https://github.com/imagine-art/imagine-js): `@imagineartofficial/sdk`, typed client with polling and retries.
- [ImagineArt CLI](https://github.com/imagine-art/cli): generate from your terminal and connect the ImagineArt MCP server with `npx imagineart`.
- [ImagineArt Skills](https://github.com/imagine-art/skills): skills for Claude Code, Codex and Cursor that make images, video, music and voice.

If this page saved you time, a ⭐ helps other developers find it. Code is [MIT](./LICENSE); the example clips and frames were made with ImagineArt.
