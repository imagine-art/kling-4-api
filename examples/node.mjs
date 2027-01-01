// Kling 4 through the ImagineArt API with @imagineartofficial/sdk.
// npm i @imagineartofficial/sdk, set IMAGINE_API_KEY, then: node examples/node.mjs
// Each generation's id is printed as soon as it starts. If the script stops before the clip is ready, pick
// the same job up again, without paying for a new one: node examples/node.mjs GENERATION_ID
import { Imagine } from "@imagineartofficial/sdk";

const FRAME_PROMPT = "Real 35mm stunt-film still, shoulder-height camera a few metres behind a young runner in his early 20s wearing a plain grey hoodie, black track pants and worn trainers, running across a flat gravel rooftop at dawn toward a low waist-high metal railing at the roof's edge. Directly beyond the railing, clearly visible, is the flat roof of the next building at exactly the same height, separated by a narrow gap about two metres wide, its gravel surface and a low parapet in plain view, so the jump is short and believable. Soft blue dawn light, pale sky, the rest of the city low and softly out of focus far behind. Kodak Vision3 250D grain, muted true-to-life colour, real fabric, correct anatomy. No text, no signs, no logos, no watermarks, no CGI sheen, no HDR.";
const VIDEO_PROMPT = "Parkour at dawn. A young runner in a grey hoodie sprints across the gravel rooftop, vaults the railing with both hands and drops a short distance onto the next roof, landing on his feet and rolling forward, camera chasing behind at shoulder height. Real stunt-film look, real weight and momentum, city in soft blue dawn light, correct anatomy, no text. Sound: footsteps on gravel, breath, wind, the landing.";

const imagine = new Imagine(); // reads IMAGINE_API_KEY
const wait = (id) => imagine.generations.wait(id, { pollIntervalMs: 5000, timeoutMs: 15 * 60_000 });

async function generate(kind, params) {
  const { id } = await imagine[kind].generate(params, { wait: false });
  console.error(`${kind} generation: ${id}`);
  return wait(id);
}

if (process.argv[2]) {
  const done = await wait(process.argv[2]);
  console.log((done.videos ?? done.images)?.[0]?.url);
  process.exit();
}

const frame = await generate("image", {
  model: "imagineart-2.0",
  input: { prompt: FRAME_PROMPT, aspect_ratio: "16:9" },
});
console.log("start frame:", frame.images?.[0]?.url);

const clip = await generate("video", { model: "kling-4.0-frames", input: { image_url: frame.images?.[0]?.url, prompt: VIDEO_PROMPT, duration: "5", resolution: "720p" } });
console.log("video:", clip.videos?.[0]?.url);
