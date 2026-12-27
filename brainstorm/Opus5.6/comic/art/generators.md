# Which image generator?

Checked 26 Dec 2026. Prices move: check again before a big run.

**Decided (D30):** image models on the author's own PC. This page compares the paid services and is kept for reference. It was written before the local tests, which are in [local-models/README.md](local-models/README.md).

**What I had recommended: Google's Nano Banana 3, by API.** Use the code-drawn figures as its reference images. Do a one-page trial before a chapter.

| | Characters across panels | Price per 2K image | Unattended from here? |
|---|---|---|---|
| **Nano Banana 3** (Google) | 14 references per image, 4 of them people | $0.050 (half that in batch) | Yes. The service is already reachable; needs a paid key |
| **GPT Image 2.6** (OpenAI) | Takes references; no published limit found. OpenAI has said its image models can struggle with recurring characters | about $0.107 (one tester's figure) | Needs a paid key and its address allowed in network settings |
| **FLUX 3 Image** (Black Forest Labs) | 1 to 10 references | $0.10 | Same as above |
| **FLUX 3 Image Klein**, on the author's PC | 1 to 10 references. Weaker model | free | His RTX 5080 (16 GB) should fit the 14 GB version. Needs an install, and the PC on |
| **Codex on the author's PC** | GPT Image, through his ChatGPT sign-in | uses up his Codex plan 3 to 5 times faster than text | Good for trials, not for chapters. Image making not tested there |
| **Midjourney** | Up to 4 references | from $10 a month | **No.** No API, and its terms ban automation |
| **Code-drawn** (`render3d.js`) | Exact, always | free | Yes, today |

## How sure is this?
- No independent test of comic panels turned up, for any of them. The pick rests on references, price and access, not on proof of better drawing.
- In the one side-by-side found, GPT Image 2.6 won 4 of 6 general tests and followed small details better; Nano Banana 3 won on editing. If the trial drops details, try GPT Image 2.6 on the same panels.
- None of these has been run by us.

## Cost
A 24-page chapter is about 120 panels. With 3 takes each, that is 360 images: **about $18 on Nano Banana 3**, $36 on FLUX 3, $39 on GPT Image 2.6. All 64 chapters: about $1,160, or half in batch.

## What code-drawn art can and can't do
- **Good:** landscapes, architecture, sky, props, wide shots, one or two people, exact consistency, correct shadows.
- **Better since the first test:** clear expressions, two or more characters, staged action (`test-page-2`).
- **Still weak:** fine acting, cloth in motion, bodies tangled together, big crowds, and hands holding small things. Every place and unusual ruler must be built by hand.

## Sources
[Google image docs](https://aistudio.google.com/docs/image-generation) · [Nano Banana 3 prices](https://www.eesel.ai/blog/nano-banana-3-pricing) · [Nano Banana 3 references](https://runware.ai/docs/models/google-gemini-nano-banana-3/guides/multi-reference-composition) · [Nano Banana 3 vs GPT Image 2.6](https://overchat.ai/ai-hub/nano-banana-3-vs-gpt-image-2-6) · [consistency roundup](https://renderreport.com/blog/best-ai-image-generators-character-consistency) · [FLUX prices](https://bfl.ai/pricing) · [local models](https://gpuwerk.com/blog/local-image-generation-models/) · [Midjourney has no API](https://ideogram.ai/blog/does-midjourney-have-an-api/) · [images in Codex](https://codex.danielvaughan.com/2026/04/27/codex-cli-image-generation-gpt-image-2-visual-development-workflows/)
