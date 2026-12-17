import { createOpenLayerError } from "../utils/errors";
import type { WorkflowPresetDefinition } from "./types";

/**
 * Batch variations, Stage 1 (docs/BATCH_GENERATION.md).
 *
 * One run, one prompt id, N images: ComfyUI samples a batch when the empty
 * latent's `batch_size` is above 1, and `retrieveOutputImages` already brings
 * every image back. What this module owns is the rule for how many a preset may
 * ask for, so the panel, the builder and the tests read one answer.
 *
 * Today's behaviour is a batch of 1, and it stays the default (D2): nobody,
 * CPU-only artists included, gets a run four times longer than they asked for.
 */
export const DEFAULT_BATCH_SIZE = 1;

/**
 * The most variations one run of this preset may sample. 1 for every preset
 * that cannot batch, so a caller can size a control without first asking
 * whether batching applies.
 */
export function getPresetMaxBatchSize(preset: WorkflowPresetDefinition): number {
  return preset.maxBatchSize ?? DEFAULT_BATCH_SIZE;
}

export function presetSupportsBatching(preset: WorkflowPresetDefinition): boolean {
  return getPresetMaxBatchSize(preset) > DEFAULT_BATCH_SIZE;
}

/**
 * Checks a requested batch size against the preset and returns it.
 *
 * It throws rather than clamping. The panel is what limits the choice, by sizing
 * its control from `getPresetMaxBatchSize`; a value past the cap reaching the
 * builder is a wiring bug, and quietly running fewer images than the artist
 * picked would read as "ComfyUI lost some".
 */
export function resolveBatchSize(preset: WorkflowPresetDefinition, requested: number): number {
  if (!Number.isInteger(requested) || requested < DEFAULT_BATCH_SIZE) {
    throw createOpenLayerError(
      "WORKFLOW_INVALID",
      `Batch size must be a whole number of at least 1; got ${String(requested)}.`
    );
  }

  const max = getPresetMaxBatchSize(preset);

  if (requested > max) {
    throw createOpenLayerError(
      "WORKFLOW_INVALID",
      max === DEFAULT_BATCH_SIZE
        ? `The ${preset.id} preset makes one image per run; it cannot make ${requested}.`
        : `The ${preset.id} preset makes at most ${max} images per run; ${requested} were asked for.`
    );
  }

  return requested;
}
