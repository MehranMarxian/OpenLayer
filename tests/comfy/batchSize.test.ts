import { readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";
import { describe, expect, it } from "vitest";
import {
  DEFAULT_BATCH_SIZE,
  getPresetMaxBatchSize,
  presetSupportsBatching,
  resolveBatchSize
} from "../../src/comfy/batchSize";
import { WORKFLOW_PRESETS, getWorkflowPreset } from "../../src/comfy/presetRegistry";
import {
  buildImg2ImgWorkflow,
  buildMultiReferenceWorkflow,
  buildSketchToImageWorkflow,
  buildStyleReferenceWorkflow,
  buildTxt2ImgWorkflow
} from "../../src/comfy/workflowBuilder";
import type { ComfyWorkflow, WorkflowInputTarget, WorkflowPresetDefinition } from "../../src/comfy/types";

// Batch variations, Stage 1: docs/BATCH_GENERATION.md, decisions D1-D4 approved
// 2026-12-16. Nothing in the panel asks for more than one image yet; these
// tests pin the plumbing the UI will stand on.

const API_DIR = join(__dirname, "../../src/workflows/api");

/** Every preset that may batch, with its D2 cap. */
const EXPECTED_CAPS: Record<string, number> = {
  "txt2img-basic": 4,
  "txt2img-krea2-turbo": 4,
  "txt2img-z-image-turbo": 4,
  "txt2img-flux2-klein": 4,
  // The three largest models: 4 x 1024 px in 12 GB is unmeasured.
  "txt2img-flux1-dev-fp8": 2,
  "txt2img-flux2-dev-gguf": 2,
  "txt2img-qwen-image-21": 2,
  "sketch2img-linecn-basic": 4,
  "sketch2img-scribble-basic": 4,
  "sketch2img-depth-basic": 4,
  "sketch2img-zimage-fun-controlnet": 4,
  "sketch2img-zimage-fun-controlnet-full": 4,
  "style-reference-sd15": 4,
  "edit-flux2-klein": 4,
  "multi-reference-flux2-klein": 4
};

/**
 * Has a `batch_size` input but must not batch: its output is a layer stack
 * whose length is already the layer count, so "four variations" means nothing.
 */
const BATCH_NODE_BUT_EXCLUDED = new Set(["unflatten-qwen-layered"]);

function readTemplate(preset: WorkflowPresetDefinition): ComfyWorkflow {
  const fileName = preset.workflowFile.split("/").pop()!;
  return JSON.parse(readFileSync(join(API_DIR, fileName), "utf8")) as ComfyWorkflow;
}

function batchTarget(preset: WorkflowPresetDefinition): WorkflowInputTarget {
  const target = preset.injections.batchSize;
  if (!target || Array.isArray(target)) {
    throw new Error(`${preset.id} has no single batchSize target`);
  }
  return target as WorkflowInputTarget;
}

/** The node every sampler in the graph takes its latent from. */
function samplerLatentSources(workflow: ComfyWorkflow): string[] {
  return Object.values(workflow)
    .filter((node) => /Sampler/.test(node.class_type) && Array.isArray(node.inputs.latent_image))
    .map((node) => (node.inputs.latent_image as [string, number])[0]);
}

function buildForPreset(preset: WorkflowPresetDefinition, batchSize?: number) {
  const common = { presetId: preset.id, prompt: "a red teapot", steps: 4, cfg: 1, seed: 7, batchSize };

  switch (preset.mode) {
    case "txt2img":
      return buildTxt2ImgWorkflow({ ...common, width: 1024, height: 1024 });
    case "img2img":
      return buildImg2ImgWorkflow({ ...common, sourceImageName: "source.png", denoise: 1 });
    case "sketch2img":
      return buildSketchToImageWorkflow({
        ...common,
        sourceImageName: "sketch.png",
        width: 1024,
        height: 1024,
        denoise: 1,
        controlStrength: 0.8
      });
    case "style-reference":
      return buildStyleReferenceWorkflow({
        ...common,
        sourceImageName: "style.png",
        width: 768,
        height: 768,
        controlStrength: 0.8
      });
    case "multi-reference":
      return buildMultiReferenceWorkflow({ ...common, referenceImageNames: ["a.png", "b.png", "c.png"] });
    default:
      throw new Error(`No batch build for mode ${preset.mode}`);
  }
}

const batchPresets = WORKFLOW_PRESETS.filter((preset) => preset.id in EXPECTED_CAPS);

describe("which presets can batch", () => {
  it("is exactly the presets whose sampler reads an empty latent with batch_size", () => {
    const fromGraphs = new Set<string>();

    for (const preset of WORKFLOW_PRESETS) {
      if (BATCH_NODE_BUT_EXCLUDED.has(preset.id)) continue;
      const fileName = preset.workflowFile.split("/").pop()!;
      if (!readdirSync(API_DIR).includes(fileName)) continue;

      const workflow = readTemplate(preset);
      const sources = samplerLatentSources(workflow);

      if (sources.length > 0 && sources.every((id) => "batch_size" in (workflow[id]?.inputs ?? {}))) {
        fromGraphs.add(preset.id);
      }
    }

    expect([...fromGraphs].sort()).toEqual(Object.keys(EXPECTED_CAPS).sort());
  });

  it("gives a cap exactly to the presets with a batchSize injection, at the D2 values", () => {
    for (const preset of WORKFLOW_PRESETS) {
      const hasInjection = Boolean(preset.injections.batchSize);
      expect(preset.maxBatchSize !== undefined, preset.id).toBe(hasInjection);
      expect(preset.maxBatchSize, preset.id).toBe(EXPECTED_CAPS[preset.id]);
    }
  });

  it("injects into the node the sampler actually reads its latent from", () => {
    expect(batchPresets).toHaveLength(Object.keys(EXPECTED_CAPS).length);

    for (const preset of batchPresets) {
      const target = batchTarget(preset);
      const workflow = readTemplate(preset);

      expect(target.inputName, preset.id).toBe("batch_size");
      expect(workflow[target.nodeId].inputs.batch_size, preset.id).toBe(1);
      expect(samplerLatentSources(workflow), preset.id).toEqual([target.nodeId]);
    }
  });

  it("keeps batch_size among the latent node's required inputs, so drift is caught at build time", () => {
    for (const preset of batchPresets) {
      const target = batchTarget(preset);
      const requirement = preset.requiredNodes.find((node) => node.id === target.nodeId);
      expect(requirement?.requiredInputs, preset.id).toContain("batch_size");
    }
  });
});

describe("resolveBatchSize", () => {
  const klein = getWorkflowPreset("txt2img-flux2-klein");
  const gguf = getWorkflowPreset("txt2img-flux2-dev-gguf");
  const img2img = getWorkflowPreset("img2img-basic");

  it("defaults every preset to one image, and only batch presets above it", () => {
    expect(DEFAULT_BATCH_SIZE).toBe(1);
    expect(getPresetMaxBatchSize(img2img)).toBe(1);
    expect(presetSupportsBatching(img2img)).toBe(false);
    expect(getPresetMaxBatchSize(klein)).toBe(4);
    expect(presetSupportsBatching(klein)).toBe(true);
  });

  it("accepts any whole number up to the cap", () => {
    expect(resolveBatchSize(klein, 1)).toBe(1);
    expect(resolveBatchSize(klein, 4)).toBe(4);
    expect(resolveBatchSize(gguf, 2)).toBe(2);
    expect(resolveBatchSize(img2img, 1)).toBe(1);
  });

  it("refuses rather than clamps a size past the cap", () => {
    expect(() => resolveBatchSize(klein, 5)).toThrow(/at most 4 images/);
    expect(() => resolveBatchSize(gguf, 3)).toThrow(/at most 2 images/);
    expect(() => resolveBatchSize(img2img, 2)).toThrow(/one image per run/);
  });

  it("refuses sizes that are not a whole number of at least 1", () => {
    for (const bad of [0, -1, 1.5, Number.NaN]) {
      expect(() => resolveBatchSize(klein, bad), String(bad)).toThrow(/whole number of at least 1/);
    }
  });
});

describe("building a batch", () => {
  it("leaves every batch preset's graph exactly as shipped when no batch size is given", async () => {
    for (const preset of batchPresets) {
      const omitted = await buildForPreset(preset);
      const one = await buildForPreset(preset, 1);

      expect(omitted.workflow[batchTarget(preset).nodeId].inputs.batch_size, preset.id).toBe(1);
      expect(one.workflow, preset.id).toEqual(omitted.workflow);
    }
  });

  it("sets the cap on the latent the sampler reads, in every built graph", async () => {
    for (const preset of batchPresets) {
      const max = getPresetMaxBatchSize(preset);
      const { workflow } = await buildForPreset(preset, max);
      const target = batchTarget(preset);

      expect(workflow[target.nodeId].inputs.batch_size, preset.id).toBe(max);
      expect(samplerLatentSources(workflow), preset.id).toEqual([target.nodeId]);
    }
  });

  it("survives a LoRA splice: the LoRA rewires model and clip, never the latent", async () => {
    const { workflow } = await buildTxt2ImgWorkflow({
      presetId: "txt2img-krea2-turbo",
      prompt: "a cinematic scene",
      width: 1024,
      height: 1024,
      steps: 8,
      cfg: 1,
      seed: 42,
      lora: { loraName: "krea2_darkbrush.safetensors", strengthModel: 0.8, strengthClip: 0.8 },
      batchSize: 4
    });

    expect(workflow["5"].inputs.batch_size).toBe(4);
    expect(samplerLatentSources(workflow)).toEqual(["5"]);
  });

  it("survives transparent output on Qwen-Image 2.1", async () => {
    const { workflow } = await buildTxt2ImgWorkflow({
      presetId: "txt2img-qwen-image-21",
      prompt: "A red ceramic teapot.",
      width: 1024,
      height: 1024,
      steps: 25,
      cfg: 1,
      seed: 5,
      transparentBackground: true,
      batchSize: 2
    });

    expect(workflow["5"].inputs.batch_size).toBe(2);
    expect(samplerLatentSources(workflow)).toEqual(["5"]);
  });

  it("refuses a batch past the cap instead of building a smaller one", async () => {
    await expect(buildForPreset(getWorkflowPreset("txt2img-flux2-dev-gguf"), 4)).rejects.toThrow(/at most 2 images/);
  });

  it("refuses a batch on img2img, whose latent is an encoded image, but lets 1 through untouched", async () => {
    const base = {
      presetId: "img2img-basic",
      prompt: "a red teapot",
      sourceImageName: "source.png",
      steps: 20,
      cfg: 6,
      seed: 7,
      denoise: 0.6
    };

    await expect(buildImg2ImgWorkflow({ ...base, batchSize: 2 })).rejects.toThrow(/one image per run/);
    expect((await buildImg2ImgWorkflow({ ...base, batchSize: 1 })).workflow).toEqual(
      (await buildImg2ImgWorkflow(base)).workflow
    );
  });
});
