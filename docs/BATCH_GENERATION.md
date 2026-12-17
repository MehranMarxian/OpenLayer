# Batch / multi-variation generation — design

Status: **decisions approved, ready to build.** Drafted 2026-08-07; facts
re-checked against the tree and D1–D4 approved by Mehran on 2026-12-16. No
batch code written yet.

Generate several variations from one prompt in a single run, look at them, and
import the one that works. Today every generation is one image, so exploring
means clicking Generate repeatedly and losing each previous result. This is the
first post-beta build (plan item P1 in `plan-beta-and-beyond.md`): the
"no credits" story made visible, and the base the planned Shots feature needs.

---

## What is actually true today

Re-checked on 2026-12-16. The August draft counted 8 eligible presets and no
multi-image retrieval; both have changed.

**ComfyUI already batches.** `batch_size` is a plain input on the empty-latent
node, and **15 shipped presets** have one (every one is currently `1`):

| Card | Presets | Latent node |
| --- | --- | --- |
| Text to Image (7) | `txt2img-basic`, `txt2img-krea2-turbo`, `txt2img-qwen-image-21` | `EmptyLatentImage` |
| | `txt2img-flux1-dev-fp8`, `txt2img-z-image-turbo` | `EmptySD3LatentImage` |
| | `txt2img-flux2-klein`, `txt2img-flux2-dev-gguf` | `EmptyFlux2LatentImage` |
| Sketch (5) | `sketch2img-linecn-basic`, `-scribble-basic`, `-depth-basic` | `EmptyLatentImage` |
| | `sketch2img-zimage-fun-controlnet`, `-full` | `EmptySD3LatentImage` |
| Style Reference (1) | `style-reference-sd15` | `EmptyLatentImage` |
| Edit, Multi-Reference (2) | `edit-flux2-klein`, `multi-reference-flux2-klein` | `EmptyFlux2LatentImage` |

`unflatten-qwen-layered` also has a `batch_size`, but its output is already a
layer stack; batching it is out of scope.

The **img2img** presets have none: they build their latent with `VAEEncode` from
the captured layer. Batching those needs a `RepeatLatentBatch` splice, the same
kind of topology change the LoRA work introduced, and is separate work.

Inpaint, outpaint, upscale, remove background, select, layer maps and
prompt-from-layer are out of scope: their output is a patch, mask or caption
tied to one region, and "four variations" is not a meaningful thing to import.

**Multi-image retrieval already exists.** Unflatten added
`ComfyClient.retrieveOutputImages` and `findImageOutputs`
(`src/comfy/comfyClient.ts`), which return every image of one SaveImage node in
ComfyUI's order. Batching reuses them; nothing new is needed on the fetch side.

**There is no `batchSize` injection name** in `WorkflowInjectionName`
(`src/comfy/types.ts`). That is the remaining Stage 1 plumbing.

**History holds 5 entries** (`HISTORY_LIMIT`, `src/ui/appConstants.ts`), each
created at generation time (`addHistoryEntry` in a tool's `commit`) with status
"not-imported". History already keeps results the artist never imported.

**Results show in two places**: each tool card's small preview
(`createResultPreviewPanel`, `src/ui/previewState.ts`) and the separate Preview
panel (`src/ui/previewPanel.ts`), which imports through `importBridge`. Both
must agree on which variation is selected.

---

## Correcting an assumption

The early concern — that batch breaks the generation controller's
one-run-at-a-time invariant (A4) — **does not hold**.

`createGenerationController` (`src/ui/generationController.ts`) gates on *which
run is current*: `publish`, `assertCanCommit` and `finish` all compare a run id.
A batch is still **one prompt, one prompt id, one run**. The controller never
inspects the result's shape; Unflatten already passes an image array through it.

So A4 is untouched. What changes is narrower:

1. **The result type** for batching tools becomes an array.
2. **Preview URL ownership (A5).** `createResultPreviewPanel` owns two URL
   slots, one result and one live frame. N results need N owned slots, all
   released together.
3. **Import** has to act on the selected variation (D1).

The risky part is the preview and import UX, not the run controller.

---

## Decisions (approved 2026-12-16)

### D1 — Import with N images: **A**

"Import to Layers" imports **only the selected** variation. A separate
"Import All" button adds every variation as its own layer. A batch of 1 behaves
exactly as today, and the bulk case is an explicit choice rather than four
full-size layers from one click.

### D2 — Batch size: **default 1, maximum 4, large models capped at 2 until measured**

- Default 1 keeps today's behaviour; nobody, CPU-only users included, gets a
  surprise slowdown.
- A time estimate appears once the batch size is above 1.
- Reference timings: FLUX.2 Klein 4B ~12 s per image (a batch of 4 in under a
  minute); `txt2img-flux2-dev-gguf` 207 s per image (a batch of 4 ~14 min).
- **VRAM is unmeasured.** Whether 4 images at 1024 px fit in 12 GB is unknown
  for FLUX.2 dev GGUF, Qwen-Image 2.1 and FLUX.1 dev, so those three start
  capped at 2. Stage 1 times each eligible model at batch 2 and 4 on the
  reference 4070 Ti (own prompts only on the shared 8188 instance; never
  interrupt or clear the queue) and sets the final per-preset caps from the
  numbers.

### D3 — History: **one entry per run, holding all its variations**

This replaces the August draft's "one entry per imported image", which would
have changed how History already works (unimported results would vanish, even
for a single image). One entry per image was also rejected: with 5 slots, one
batch of 4 would evict almost the whole history.

- The card shows the selected variation and re-imports that one.
- All variations share one seed, and the seed alone cannot rebuild variation 3,
  so layer metadata records the variation as well, e.g. "seed 123, variation 3
  of 4".

### D4 — First pass: **Text to Image only**

The first visible PR adds the thumbnail strip to the Text to Image card **and**
the Preview panel (where results are actually judged), for its 7 presets. One
card per PR matches the house rule for panel markup and CSS changes, each gated
on a Photoshop screenshot.

Follow-up PRs switch the same strip on elsewhere, one card each:
**Multi-Reference first** (Shots builds on batch + Multi-Reference), then
Sketch, Edit and Style Reference.

---

## Proposed design

### Setting the batch size

A new `batchSize` injection name targeting each eligible preset's existing
empty-latent node, one line per preset in its injection map. **No graph
surgery.** The per-preset cap from D2 lives in the registry beside it so the
UI, the bridge and tests read one source.

### Getting N images back

Batching tools pass `retrieve: client.retrieveOutputImages` to the pipeline, as
Unflatten does. Non-batching tools keep `retrieveFirstOutputImage` untouched.

### Preview

The result area gains a **thumbnail strip** under the main image. The main image
shows the selected variation; clicking a thumbnail selects it. With a batch of
1 the strip is hidden and the panel behaves exactly as today, which is what
keeps the change safe for every existing flow. The Preview panel mirrors the
selection through the preview hub and imports the selected one through
`importBridge`.

Ownership: one `OwnedObjectUrl` per variation, released as a set whenever a new
run commits or the panel clears. The existing single `resultUrl` slot becomes
the *selected* one, so `showResult(blob)` keeps working for non-batch tools.

### Live preview during the run

Unchanged. ComfyUI streams preview frames for the batch as one strip or the
first member depending on the sampler; the existing `showProgress` path handles
either, and the thumbnail strip appears only once the run completes.

---

## Staging

1. **Batch-size plumbing + measurement** — `batchSize` injection and per-preset
   caps on the 15 eligible presets, tests, and the D2 timing/VRAM run. No UI.
   Nothing user-visible changes because the panel still asks for 1.
2. **Text to Image strip + selection + import** — the real UI work, on the Text
   to Image card and the Preview panel, gated on a Photoshop screenshot.
3. **Other cards**, one PR each: Multi-Reference, Sketch, Edit, Style Reference.
4. **img2img batching** — `RepeatLatentBatch` splice, reusing the LoRA insertion
   machinery. Separate piece.

---

## What this design does not do

- No parallel runs. One prompt, one run, one cancel — unchanged.
- No change to cancellation: cancelling a batch cancels the whole prompt, as it
  does now.
- No re-roll-one-variation feature. That needs per-image seeds and is a
  different design.
