export type WorkflowPreset =
  | "txt2img-basic"
  | "img2img-basic"
  | "txt2img-flux1-dev-fp8"
  | "txt2img-flux2-dev-gguf"
  | "txt2img-flux2-klein"
  | "img2img-flux2-klein"
  | "edit-flux2-klein"
  | "txt2img-z-image-turbo"
  | "img2img-z-image-turbo"
  | "txt2img-krea2-turbo"
  | "img2img-krea2-turbo"
  | "txt2img-qwen-image-21"
  | "edit-qwen-image-21"
  | "multi-reference-qwen-image-21"
  | "prompt-from-layer-florence2"
  | "sketch2img-linecn-basic"
  | "sketch2img-scribble-basic"
  | "sketch2img-depth-basic"
  | "sketch2img-zimage-fun-controlnet"
  | "sketch2img-zimage-fun-controlnet-full"
  | "inpaint-basic"
  | "inpaint-flux-fill-basic"
  | "inpaint-flux-fill-cropstitch"
  | "inpaint-flux2-klein"
  | "outpaint-flux-fill-basic"
  | "upscale-basic"
  | "upscale-seedvr2-3b"
  | "inpaint-lama"
  | "inpaint-lama-klein"
  | "style-reference-sd15"
  | "multi-reference-flux2-klein"
  | "unflatten-qwen-layered"
  | "remove-background-birefnet"
  | "select-sam31"
  | "camera-angle-qwen-edit-2511"
  | "layer-maps-depth"
  | "layer-maps-lineart"
  | "layer-maps-normal"
  | "enhance-prompt-superprompt";
export type WorkflowMode =
  | "txt2img"
  | "img2img"
  | "sketch2img"
  | "inpaint"
  | "outpaint"
  | "prompt"
  | "upscale"
  | "style-reference"
  | "multi-reference"
  | "unflatten"
  | "remove-background"
  | "layer-maps"
  | "enhance-prompt"
  | "select"
  | "camera-angle";
export type ModelFamily = "sd1" | "sdxl" | "sd3" | "flux" | "flux2" | "zImage" | "unknown";
export type WorkflowToolType = WorkflowMode | "realtime";
export type WorkflowLoaderType =
  | "checkpoint"
  | "diffusion-model-stack"
  | "vision-language"
  | "upscale"
  | "background-removal"
  /**
   * Depth/normal/line-art preprocessors. Only the depth preset actually offers
   * a choice of weights; line art and normals each load exactly one annotator
   * and expose no picker at all.
   */
  | "layer-map"
  | "prompt-expander"
  /** An object-removal model that fills a mask from its surroundings (LaMa). */
  | "inpaint-model"
  /** A text-prompted segmentation model that returns a mask (SAM 3.1). */
  | "segmentation";
export type WorkflowControlId =
  | "prompt"
  | "negativePrompt"
  | "width"
  | "height"
  | "steps"
  | "cfg"
  | "guidance"
  | "denoise"
  | "seed"
  | "task"
  | "numBeams"
  | "controlStrength"
  | "maskBlur"
  | "layerCount"
  | "contextPadding"
  | "outpaintLeft"
  | "outpaintTop"
  | "outpaintRight"
  | "outpaintBottom"
  | "outpaintFeathering";
export type WorkflowPhotoshopInputKind = "canvas" | "active-layer" | "selection" | "selection-mask";
export type WorkflowPhotoshopInputRequirement =
  | WorkflowPhotoshopInputKind
  | {
    anyOf: readonly WorkflowPhotoshopInputKind[];
    label: string;
  };
export type WorkflowOutputKind =
  | "full-image"
  | "source-sized-image"
  | "selection-patch"
  | "transparent-patch"
  | "layer-mask-candidate"
  | "prompt-text"
  | "upscaled-image"
  /** The source's own pixels, unchanged, carrying a new alpha channel. */
  | "cutout-image"
  /** A black-and-white mask of the source's size, white where the subject is. */
  | "selection-mask";
export type WorkflowOutputSize =
  | "preset"
  | "source"
  | "selection-context"
  | "none"
  | "upscaled"
  /** Derived from the first reference after it is normalised to 1 MP. */
  | "first-reference";
export type WorkflowImportBehavior = "new-layer" | "aligned-layer" | "future-layer-mask" | "selection" | "none";

export type WorkflowCapabilityUiHints = {
  showModelSelector: boolean;
  modelSelectorLabel: string;
  primaryActionLabel: string;
  warning?: string;
  experimentalNote?: string;
  /**
   * One line shown on the tool screen itself, beside the model picker, and
   * swapped when the preset changes. Written with textContent, so literal
   * prompt syntax such as `<image1>` is safe here.
   */
  screenHint?: string;
  hiddenControls?: readonly WorkflowControlId[];
};

export type WorkflowCapability = {
  toolType: WorkflowToolType;
  loaderType: WorkflowLoaderType;
  artistLabel: string;
  technicalLabel: string;
  requiredPhotoshopInputs: readonly WorkflowPhotoshopInputRequirement[];
  controls: readonly WorkflowControlId[];
  output: {
    kind: WorkflowOutputKind;
    size: WorkflowOutputSize;
    importBehavior: WorkflowImportBehavior;
  };
  uiHints: WorkflowCapabilityUiHints;
};

export type ComfyHardwareDevice = {
  name: string;
  type: string;
  index?: number;
  vramTotalBytes?: number;
  vramFreeBytes?: number;
  torchVramTotalBytes?: number;
  torchVramFreeBytes?: number;
};

export type ComfySystemStats = {
  devices: ComfyHardwareDevice[];
  system?: {
    os?: string;
    ramTotalBytes?: number;
    ramFreeBytes?: number;
    comfyuiVersion?: string;
    pythonVersion?: string;
    pytorchVersion?: string;
  };
};

export type ComfyModelInventory = {
  checkpoints: string[];
  diffusionModels: string[];
  clipModels: string[];
  vaeModels: string[];
  controlNetModels: string[];
  visionLanguageModels: string[];
  upscaleModels: string[];
  modelPatches: string[];
  clipVisionModels: string[];
  ipAdapterModels: string[];
  backgroundRemovalModels: string[];
  inpaintModels: string[];
  loraModels: string[];
  missingSources: string[];
};

export type ComfyWorkflow = Record<string, ComfyWorkflowNode>;

export type ComfyWorkflowNode = {
  class_type: string;
  inputs: Record<string, unknown>;
  _meta?: {
    title?: string;
  };
};

export type BuildWorkflowOptions = {
  presetId?: string;
  prompt: string;
  negativePrompt?: string;
  checkpointName?: string;
  width: number;
  height: number;
  steps: number;
  cfg: number;
  seed: number;
  lora?: WorkflowLoraSelection;
  /**
   * Keep the decode's alpha and ask the model for a transparent background.
   * Only presets with `transparentOutput` honour it; the builder refuses it
   * elsewhere rather than quietly returning an opaque picture.
   */
  transparentBackground?: boolean;
  /** Variations to sample in one run. Omitted leaves the graph as shipped. */
  batchSize?: number;
};

export type BuildImageToImageWorkflowOptions = {
  presetId?: string;
  prompt: string;
  negativePrompt?: string;
  checkpointName?: string;
  sourceImageName: string;
  steps: number;
  cfg: number;
  seed: number;
  denoise: number;
  requiredModelSelections?: Record<string, string>;
  lora?: WorkflowLoraSelection;
  /**
   * The captured layer is a cut-out. Presets with `transparentOutput` then
   * return the model's alpha instead of flattening it; others ignore this,
   * because an opaque edit of a cut-out is still a correct edit.
   */
  keepTransparency?: boolean;
  /**
   * The source is a selection's context crop with the selection in its alpha
   * channel. Only presets with `selectionEdit` accept it; strength comes from
   * `selectionEditStrength` in selectionEdit.ts.
   */
  selectionEdit?: { strength: number };
  /**
   * Extra layers the instruction can name as <image2>, <image3>...; the
   * captured source is always <image1>. Only presets with an
   * `encoder-image-slots` referenceChain accept them.
   */
  referenceImageNames?: readonly string[];
  /**
   * Variations to sample in one run. Omitted leaves the graph as shipped. Only
   * presets with an empty latent accept more than 1 (edit-flux2-klein here;
   * true img2img encodes the source and has nothing to batch).
   */
  batchSize?: number;
};

export type BuildSketchToImageWorkflowOptions = BuildImageToImageWorkflowOptions & {
  controlStrength: number;
  /** Size the latent is sampled at, after any `minimumGenerationSize` floor. */
  width: number;
  height: number;
  /**
   * Size the finished image is scaled back to — the captured source size.
   * Only presets declaring `minimumGenerationSize` need this; without it the
   * generation size and the output size are the same thing.
   */
  outputWidth?: number;
  outputHeight?: number;
};

// Inpaint and outpaint return a patch tied to one region, so they do not take
// the img2img batch size even though they share the rest of its options.
export type BuildInpaintWorkflowOptions = Omit<BuildImageToImageWorkflowOptions, "batchSize"> & {
  maskImageName: string;
  width?: number;
  height?: number;
};

/**
 * Unlike every other captured-source preset, output size is independent of the
 * reference photo's own dimensions -- the reference drives mood/style only, so
 * width/height are the artist's own choice, the same as txt2img.
 */
export type BuildStyleReferenceWorkflowOptions = {
  presetId?: string;
  prompt: string;
  negativePrompt?: string;
  checkpointName?: string;
  sourceImageName: string;
  width: number;
  height: number;
  steps: number;
  cfg: number;
  seed: number;
  controlStrength: number;
  requiredModelSelections?: Record<string, string>;
  /** Variations to sample in one run. Omitted leaves the graph as shipped. */
  batchSize?: number;
};

/**
 * Unlike every other image preset, this one takes a *list* of captured layers.
 * Output size is not the artist's choice and not the canvas size: reference 1
 * is normalised to 1 MP and drives the empty latent, so it sets the frame.
 */
export type BuildMultiReferenceWorkflowOptions = {
  presetId?: string;
  prompt: string;
  negativePrompt?: string;
  checkpointName?: string;
  /** In chain order. The first entry sets the output canvas. */
  referenceImageNames: readonly string[];
  steps: number;
  cfg: number;
  seed: number;
  requiredModelSelections?: Record<string, string>;
  lora?: WorkflowLoraSelection;
  /** Variations to sample in one run. Omitted leaves the graph as shipped. */
  batchSize?: number;
};

/**
 * No width/height: the layered latent is sized from the captured source, so the
 * decomposition always comes back at the size that went in. No denoise: this
 * takes an existing picture apart rather than re-sampling it.
 */
export type BuildUnflattenWorkflowOptions = {
  presetId?: string;
  /**
   * A plain description of the picture. The graph conditions the decomposition
   * on it, so it describes what is already there rather than asking for
   * something new.
   */
  prompt: string;
  negativePrompt?: string;
  checkpointName?: string;
  sourceImageName: string;
  /**
   * How many plates to ask for. The run returns this many PLUS ONE image: index
   * 0 is the flattened composite. Layers past what the picture actually
   * contains come back blank rather than invented, so this is a ceiling and not
   * a promise -- see docs/unflatten-gate-findings.md, Q7.
   */
  layerCount: number;
  steps: number;
  cfg: number;
  seed: number;
  requiredModelSelections?: Record<string, string>;
  lora?: WorkflowLoraSelection;
};

/**
 * No width/height: the first reference sets the canvas. No denoise: it is fixed
 * at 1, which is the technique rather than a default.
 */
export type UnflattenSettingsInput = {
  layerCount: string;
  steps: string;
  seed: string;
};

export type UnflattenSettingsValidation = {
  settings: {
    layerCount: number;
    steps: number;
    seed: number;
  };
  warnings: string[];
};

export type CameraAngleSettingsInput = {
  seed: string;
};

export type CameraAngleSettingsValidation = {
  settings: {
    seed: number;
  };
  warnings: string[];
};

export type MultiReferenceSettingsInput = {
  steps: string;
  cfg: string;
  seed: string;
};

export type MultiReferenceSettingsValidation = {
  settings: {
    steps: number;
    cfg: number;
    seed: number;
  };
  warnings: string[];
};

export type BuildOutpaintWorkflowOptions = Omit<BuildImageToImageWorkflowOptions, "batchSize"> & {
  left: number;
  top: number;
  right: number;
  bottom: number;
  feathering: number;
};

export type BuildPromptFromLayerWorkflowOptions = {
  presetId?: string;
  sourceImageName: string;
  task: string;
  numBeams: number;
  seed: number;
};

export type BuildRemoveBackgroundWorkflowOptions = {
  presetId?: WorkflowPreset;
  sourceImageName: string;
  modelName: string;
};

export type BuildSelectWorkflowOptions = {
  presetId?: WorkflowPreset;
  sourceImageName: string;
  modelName: string;
  /** What the artist typed. The builder adds SAM's `:N` count where it is missing. */
  prompt: string;
};

export type BuildCameraAngleWorkflowOptions = {
  presetId?: WorkflowPreset;
  sourceImageName: string;
  direction: string;
  height: string;
  distance: string;
  seed: number;
};

export type BuildUpscaleWorkflowOptions = {
  presetId?: string;
  sourceImageName: string;
  modelName: string;
  /** The captured source size, checked against the preset's upscaleOutputLimit. */
  sourceDimensions?: { width: number; height: number };
  /** Total VRAM ComfyUI reports, or null when it could not be read. */
  vramTotalBytes?: number | null;
};

export type WorkflowUpscaleOutputLimit = {
  /** Must equal the multiplier baked into the bundled graph. */
  scale: number;
  /** The largest output measured to run at full speed, and the card it ran on. */
  measuredMaxOutputPixels: number;
  measuredVramTotalBytes: number;
  /** Measured VRAM growth per output pixel; moves the limit to other cards. */
  vramBytesPerOutputPixel: number;
  /** Never refused below this, whatever the VRAM arithmetic says. */
  minOutputPixels: number;
};

export type BuildEnhancePromptWorkflowOptions = {
  presetId?: WorkflowPreset;
  /** The draft the artist typed, taken from whichever prompt box asked. */
  draftPrompt: string;
  /** What to do with it, e.g. "Expand the following prompt to add more detail". */
  instruction?: string;
  /** Length cap on the expansion, not on the draft. */
  maxNewTokens?: number;
};

export type BuildLayerMapsWorkflowOptions = {
  presetId?: WorkflowPreset;
  sourceImageName: string;
  /**
   * The captured source's own pixel dimensions. Injected into the graph's
   * ImageScale so the finished map is pixel-for-pixel its source and sits over
   * the layer it describes.
   */
  sourceWidth: number;
  sourceHeight: number;
  /** Depth only; line art and normals load a fixed annotator. */
  modelName?: string;
};

export type BuildWorkflowResult = {
  workflow: ComfyWorkflow;
  seed: number;
  preset: WorkflowPresetDefinition;
};

export type WorkflowNodeRequirement = {
  id: string;
  classType: string;
  requiredInputs: string[];
};

export type WorkflowInputTarget = {
  nodeId: string;
  inputName: string;
};

export type WorkflowInjectionName =
  | "checkpoint"
  | "positivePrompt"
  | "negativePrompt"
  | "width"
  | "height"
  | "seed"
  | "steps"
  | "cfg"
  | "denoise"
  | "sourceImage"
  | "maskImage"
  | "outputWidth"
  | "outputHeight"
  | "task"
  | "numBeams"
  | "controlStrength"
  | "outpaintLeft"
  | "outpaintTop"
  | "outpaintRight"
  | "outpaintBottom"
  | "outpaintFeathering"
  /**
   * How many plates the layered decomposition returns. The graph gives back
   * layerCount + 1 images: index 0 is the flattened composite, and the layers
   * run back-to-front from index 1.
   */
  | "layerCount"
  /**
   * How many variations one run samples: the empty-latent node's `batch_size`.
   * Only presets whose sampler reads an empty latent can batch; see
   * `maxBatchSize` and docs/BATCH_GENERATION.md.
   */
  | "batchSize";

export type WorkflowInjectionTargetList = WorkflowInputTarget | readonly WorkflowInputTarget[];

/** Where a link starts: a node and one of its output slots. */
export type WorkflowLinkSource = {
  nodeId: string;
  slot: number;
};

/**
 * How to splice an optional `LoraLoader` into a preset's graph.
 *
 * Every other injection sets a *value* on a node the shipped workflow already
 * contains. A LoRA cannot work that way: core `LoraLoader` offers no "none"
 * entry — `lora_name` is a combo of files that exist — so a permanently wired
 * loader would force every user to own and load a LoRA they may not want. The
 * node is therefore absent from the shipped workflow and spliced in only when
 * an artist actually picks one, which is the first and only case where building
 * a workflow changes its topology rather than its values.
 *
 * The wiring is declared here rather than inferred because inferring it means
 * guessing which MODEL and CLIP edges are the "main" ones, and a wrong guess
 * silently produces an image with the LoRA applied to nothing.
 */
export type WorkflowLoraInsertion = {
  /** Id the inserted node takes. Must not already exist in the workflow. */
  nodeId: string;
  /**
   * Filename fragments that suggest a LoRA was trained for this preset's model.
   * Used only to label the dropdown, never to hide an entry -- see
   * `loraCompatibility.ts` for why nothing stronger is available.
   */
  familyTokens?: readonly string[];
  /** Feeds the loader's `model` input — normally the diffusion model loader. */
  modelSource: WorkflowLinkSource;
  /** Feeds the loader's `clip` input — normally the text encoder loader. */
  clipSource: WorkflowLinkSource;
  /** Inputs reading the model directly, rewired to the loader's MODEL output. */
  modelConsumers: readonly WorkflowInputTarget[];
  /** Inputs reading the CLIP directly, rewired to the loader's CLIP output. */
  clipConsumers: readonly WorkflowInputTarget[];
};

/** An artist's LoRA choice. Absent or nameless means "no LoRA". */
export type WorkflowLoraSelection = {
  loraName: string;
  strengthModel: number;
  strengthClip: number;
};

/**
 * How to grow a preset's single shipped reference slot into a chain of them.
 *
 * This is the second place a workflow's topology changes at build time, and it
 * changes for a different reason than `WorkflowLoraInsertion`. A LoRA is
 * optional and absent by default; references are mandatory and *variable in
 * number*. Every other preset takes exactly one captured image, so its graph
 * can ship complete and the builder only sets values. Here the artist decides
 * how many layers to compose, and each one needs its own
 * `LoadImage -> ImageScaleToTotalPixels -> VAEEncode` triple plus a
 * `ReferenceLatent` on each conditioning branch.
 *
 * The alternative -- shipping a fixed number of slots and pruning the unused
 * ones -- was rejected because the pruned graph is what gets validated and sent,
 * so a bug in the pruning shows up as a ComfyUI error about a node the artist
 * never asked for.
 *
 * The shipped workflow therefore contains reference 1 fully wired, exactly as
 * `edit-flux2-klein` does, and references 2..n are cloned from it. Reference 1
 * stays special: `GetImageSize` reads its scaled image and drives the empty
 * latent, so the first reference sets the output canvas. Chain order is also a
 * real quality lever -- see `docs/multi-reference-gate-findings.md`, where
 * moving a bicycle ahead of a dog fixed a reproducible duplication.
 */
export type WorkflowReferenceChain = WorkflowReferenceLatentChain | WorkflowEncoderImageSlots;

/** FLUX.2 Klein: one `ReferenceLatent` per reference, chained on both branches. */
export type WorkflowReferenceLatentChain = {
  kind: "reference-latent";
  /** Slot-1 nodes cloned once per additional reference. */
  loadImage: string;
  scale: string;
  encode: string;
  /** Slot-1 `ReferenceLatent` nodes; the head of each conditioning chain. */
  referenceIntoPositive: string;
  referenceIntoNegative: string;
  /** Inputs that must end up reading the *tail* of each chain. */
  positiveConsumer: WorkflowInputTarget;
  negativeConsumer: WorkflowInputTarget;
  /**
   * Prepended to every generated node id. Must not prefix any shipped id, or a
   * clone would overwrite a real node and still validate.
   */
  generatedNodeIdPrefix: string;
  /**
   * Upper bound on references, and a guard rather than a quality cliff -- gate
   * testing found no count at which identity degrades. It exists so a runaway
   * caller cannot build a thousand-node graph.
   */
  maximumReferences: number;
};

/**
 * Qwen-Image 2.1: every reference is an image input on the ONE text-encode
 * node, `images.image_1` .. `images.image_16` (an autogrow input -- /object_info
 * declares only the parent, `images`). There is no conditioning chain to grow;
 * each extra reference is a cloned `LoadImage -> JoinImageWithAlpha` pair
 * plugged into the next numbered slot. The artist addresses them in the prompt
 * as `<image1>`, `<image2>` ..., so list order is prompt order, and image_1 is
 * the canvas: the encoder sizes the sampling latent from it.
 */
export type WorkflowEncoderImageSlots = {
  kind: "encoder-image-slots";
  /** Slot-1 `LoadImage`, cloned once per additional reference. */
  loadImage: string;
  /** Slot-1 `JoinImageWithAlpha`, cloned alongside it so cut-outs stay cut out. */
  keepAlpha: string;
  /** The node whose numbered image inputs receive the references. */
  encoder: string;
  /** Slot *k* is written to `${inputPrefix}${k}`. */
  inputPrefix: string;
  /** Same contract as the reference-latent chain's prefix. */
  generatedNodeIdPrefix: string;
  /**
   * Measured to three on a 12 GB card, at about +29 s per reference. The
   * encoder accepts sixteen; the bound is time, not quality.
   */
  maximumReferences: number;
};

/**
 * How a preset hands Photoshop a transparent layer instead of an opaque one.
 *
 * Qwen-Image 2.1's VAE decodes RGBA for every picture, so its shipped graphs
 * end in SplitImageWithAlpha to make ordinary results genuinely opaque. Keeping
 * transparency is therefore a rewire, not a second graph: SaveImage is pointed
 * back at the node that still carries the alpha.
 */
export type WorkflowTransparentOutput = {
  /** The SaveImage input to rewire. */
  saveImage: WorkflowInputTarget;
  /** The node whose IMAGE output (slot 0) still has the decode's alpha. */
  rgbaSource: string;
  /**
   * Wraps the artist's prompt when generating from nothing -- the phrasing the
   * model was trained to answer with an alpha channel. Absent for edits, where
   * a cut-out source carries its own transparency through (measured: 69% clear
   * in, 69% clear out, with no mention of it in the instruction).
   */
  promptWrapper?: { prefix: string; suffix: string };
};

/**
 * Where an edit graph is rewired to edit only a selection. The uploaded PNG
 * carries the selection in its alpha, so `LoadImage` hands back the crop on
 * output 0 and the selection as a mask on output 1. The builder feeds the
 * encoder the plain RGB (the alpha is a selection now, not transparency),
 * colour-matches the edit from the untouched ring, and saves it with a
 * feathered alpha, so it imports as a layer that shows only the edited area.
 */
export type WorkflowSelectionEdit = {
  loadImage: string;
  /** The encoder input that normally reads the alpha-rejoined source. */
  encoderImage: WorkflowInputTarget;
  /** The node whose output 0 is the finished RGB edit at the crop's size. */
  editedImage: string;
  saveImage: WorkflowInputTarget;
  /** Must not prefix any shipped node id. */
  generatedNodeIdPrefix: string;
};

export type WorkflowInjectionTargets = Partial<Record<WorkflowInjectionName, WorkflowInjectionTargetList>>;

export type WorkflowModelSourceKind =
  | "checkpoint"
  | "diffusion-model-stack"
  | "clip"
  | "vae"
  | "controlnet"
  | "vision-language"
  | "upscale"
  | "model-patch"
  | "clip-vision"
  | "ip-adapter"
  | "background-removal"
  /** Depth/normal/line-art annotator weights, loaded by the preprocessor itself. */
  | "layer-map"
  /** A text-to-text prompt expander, loaded by its own node. */
  | "prompt-expander"
  /** An object-removal model that fills a mask from its surroundings (LaMa). */
  | "inpaint-model"
  /** A text-prompted segmentation model (SAM 3.1), loaded as a checkpoint. */
  | "segmentation"
  /** A LoRA the graph cannot run without, loaded by LoraLoaderModelOnly. */
  | "lora";

export type WorkflowModelSource = {
  kind: WorkflowModelSourceKind;
  objectInfoNode: string;
  inputName: string;
  label: string;
};

/**
 * The folder under ComfyUI's `models/` that a loader actually reads from.
 * Kept as a closed union so a typo cannot invent a folder that ComfyUI will
 * never scan — the wrong-folder mistake is this project's most common setup
 * failure and it fails silently, as "model not found".
 */
export type WorkflowModelFolder =
  | "checkpoints"
  | "diffusion_models"
  | "text_encoders"
  | "vae"
  | "controlnet"
  | "upscale_models"
  | "LLM"
  | "model_patches"
  | "clip_vision"
  | "ipadapter"
  | "background_removal"
  | "lama"
  | "loras";

/**
 * A model whose terms have to be accepted by a person before it is fetched.
 * Its presence means "do not download this without explicit consent", even
 * when `downloadUrl` resolves without credentials.
 */
export type WorkflowModelLicenseGate = {
  /** Licence name as the publisher writes it. */
  name: string;
  /** Where the actual terms live. */
  url: string;
  /** The restriction in one sentence, for a setup README or a dialog. */
  summary: string;
};

export type WorkflowModelDownloadLayout = "file" | "repo-folder";

export type WorkflowRequiredModel = WorkflowModelSource & {
  modelName: string;
  acceptedModelNames?: readonly string[];
  setupHint?: string;
  /**
   * Direct download URL. Every URL in the registry was verified with a live
   * HEAD request; see `downloadSizeBytes` for the Content-Length observed at
   * the time. Absent when no unauthenticated URL exists.
   */
  downloadUrl?: string;
  /** Human-readable page for the model: licence, model card, release notes. */
  sourcePageUrl?: string;
  /** Content-Length observed when the URL was verified. Used to warn about disk cost. */
  downloadSizeBytes?: number;
  /**
   * SHA-256 Hugging Face publishes for the file (the X-Linked-Etag of the
   * un-followed HEAD response, which is the LFS object id). A download that
   * runs start to finish in one session is checked against it before it gets
   * the model's name. Recorded with `downloadSizeBytes`; when upstream
   * re-uploads a file both change, and the download refuses rather than
   * installing a file that is not the one recorded.
   */
  sha256?: string;
  /** `repo-folder` models are a directory of files, not a single download. */
  downloadLayout?: WorkflowModelDownloadLayout;
  /** Set when a person must accept terms before the file may be fetched. */
  licenseGate?: WorkflowModelLicenseGate;
  /**
   * Only for the rare loader whose folder is not implied by its node class.
   * Leave unset: the folder is derived from `objectInfoNode` so the mapping
   * lives in exactly one place (`src/comfy/modelFolders.ts`).
   */
  targetFolder?: WorkflowModelFolder;
};

export type WorkflowRecommendedSettings = {
  steps?: number;
  cfg?: number;
  /**
   * Only for sketch presets whose ControlNet wants a different strength from
   * the panel's global default. The Z-Image Fun ControlNet lite weights apply
   * control to 3 layer blocks where the full weights use 15, so they need 1.0
   * to hold a sketch where 0.8 barely controls at all -- measured, not guessed.
   */
  controlStrength?: number;
  /**
   * The size the preset is made for, when the panel's size fields should move
   * to it on selecting the preset. Only FLUX.2 Klein declares one: the panel's
   * 512 x 512 default is an SD 1.5 size, and Klein sampled at 512 looks soft
   * next to the 1024 it is trained for (the 2026-10-16 fresh-install
   * walkthrough opened on Klein at 512). Absent means "leave the size alone".
   */
  width?: number;
  height?: number;
  /**
   * Only for Inpaint presets that fail at the panel's default denoise. Remove
   * object (LaMa + Klein) is one: at 0.75 the LaMa fill stays visible as grain,
   * while 0.85 and 1 came back clean (measured 2026-10-30).
   */
  denoise?: number;
};

export type WorkflowPresetDefinition = {
  id: WorkflowPreset;
  label: string;
  /** Artist-facing name of the model or approach; the tool name is shown separately. */
  displayName: string;
  mode: WorkflowMode;
  description: string;
  workflowFile: string;
  sourceWorkflowFile?: string;
  status: "stable" | "experimental" | "todo";
  recommendedSettings?: WorkflowRecommendedSettings;
  /**
   * Smallest long edge, in pixels, this preset's model can actually render at.
   *
   * Set only where the model has a native resolution well above the canvas
   * sizes artists work at. Z_image_Turbo is one: on a 447px document it would
   * otherwise sample a 28x28 latent, which does not resolve into an image at
   * all -- it returns the ControlNet's own line map over a maze-like texture.
   * The builder scales the generation up to this floor, keeps the source
   * aspect, and scales the finished image back down to the captured size, so
   * the imported layer still matches the artist's canvas.
   */
  minimumGenerationSize?: number;
  supportedModelFamilies: ModelFamily[];
  experimentalModelFamilies: ModelFamily[];
  modelSource: WorkflowModelSource;
  modelStack?: WorkflowRequiredModel[];
  injections: WorkflowInjectionTargets;
  requiredNodes: WorkflowNodeRequirement[];
  requiredModels?: WorkflowRequiredModel[];
  capability?: WorkflowCapability;
  /** Present only on presets that can take an optional LoRA. */
  loraInsertion?: WorkflowLoraInsertion;
  /** Present only on presets that compose a variable number of references. */
  referenceChain?: WorkflowReferenceChain;
  /** Present only on presets whose model can return a real alpha channel. */
  transparentOutput?: WorkflowTransparentOutput;
  /** Present only on edit presets that can edit just a selection. */
  selectionEdit?: WorkflowSelectionEdit;
  /**
   * The SaveImage input of a preset whose output is ALWAYS transparent and is
   * imported at a captured position (Remove Background). The builder anchors
   * its corners; see anchorPlacementCorners in workflowBuilder.ts.
   */
  placementAnchor?: WorkflowInputTarget;
  /**
   * Present only on upscale presets whose cost grows with the output size and
   * that therefore refuse an oversized source before submitting it. `scale` must
   * equal the multiplier baked into the bundled graph (a test holds them
   * together); the limit itself moves with the card's VRAM, see
   * upscaleOutputLimit.ts.
   */
  upscaleOutputLimit?: WorkflowUpscaleOutputLimit;
  compatibilityNote?: string;
  disabledReason?: string;
  /**
   * Inpaint only: grow the captured selection mask outward by this many pixels
   * before it is uploaded, and import with the same grown mask. For removal
   * presets, where a selection that hugs the object leaves its outline just
   * outside the mask. See src/photoshop/maskGrow.ts.
   */
  maskGrowPixels?: number;
  /**
   * The most variations one run of this preset may ask for (D2 in
   * docs/BATCH_GENERATION.md). Absent means the preset cannot batch: its latent
   * comes from an encoded image, or its output is a patch, mask or layer stack
   * where "four variations" means nothing. Present exactly when the preset has
   * a `batchSize` injection, which a test enforces.
   *
   * The three largest models start at 2 because whether four 1024 px images fit
   * in 12 GB has not been measured; the cap moves once it has.
   */
  maxBatchSize?: number;
};

export type ComfyPromptResponse = {
  prompt_id: string;
  number?: number;
  node_errors?: Record<string, unknown>;
};

export type ComfyImageOutput = {
  filename: string;
  subfolder?: string;
  type?: string;
};

export type ComfyHistoryItem = {
  prompt?: unknown[];
  outputs?: Record<string, ComfyNodeOutput>;
  status?: {
    status_str?: string;
    completed?: boolean;
    messages?: unknown[];
  };
};

export type ComfyNodeOutput = {
  images?: ComfyImageOutput[];
  text?: unknown;
  texts?: unknown;
  string?: unknown;
  strings?: unknown;
  caption?: unknown;
  [key: string]: unknown;
};

export type ComfyHistoryResponse = Record<string, ComfyHistoryItem>;

export type GeneratedImageResult = {
  blob: Blob;
  filename: string;
  mimeType: string;
};

/**
 * The result of a run that produced several images, as a wrapper rather than a
 * bare array.
 *
 * The wrapper is load-bearing, not decoration. `bindDocumentContext` binds a
 * result to its originating document with `{ ...value, originatingDocument }`,
 * and spreading an array into an object turns it into `{0: ..., 1: ...}` --
 * still an object, so it typechecks, but with no `length`, no `map`, and no
 * order anyone can rely on. Anything committed through the pipeline has to
 * survive that spread.
 */
export type GeneratedImageSet = {
  /** ComfyUI's own output order. For a layered run this is the stacking order. */
  images: readonly GeneratedImageResult[];
};

export type ComfyUploadImageResponse = {
  name?: string;
  subfolder?: string;
  type?: string;
};

export type GenerationSettings = {
  width: number;
  height: number;
  steps: number;
  cfg: number;
  seed: number;
};

export type ImageToImageSettings = {
  steps: number;
  cfg: number;
  seed: number;
  denoise: number;
};

export type SketchToImageSettings = ImageToImageSettings & {
  controlStrength: number;
};

export type OutpaintSettings = ImageToImageSettings & {
  left: number;
  top: number;
  right: number;
  bottom: number;
  feathering: number;
};

export type StyleReferenceSettings = GenerationSettings & {
  controlStrength: number;
};

export type GenerationSettingsInput = {
  width: string;
  height: string;
  steps: string;
  cfg: string;
  seed: string;
};

export type ImageToImageSettingsInput = {
  steps: string;
  cfg: string;
  seed: string;
  denoise: string;
};

export type SketchToImageSettingsInput = ImageToImageSettingsInput & {
  controlStrength: string;
};

export type OutpaintSettingsInput = ImageToImageSettingsInput & {
  left: string;
  top: string;
  right: string;
  bottom: string;
  feathering: string;
};

export type StyleReferenceSettingsInput = GenerationSettingsInput & {
  controlStrength: string;
};

export type GenerationSettingsValidation = {
  settings: GenerationSettings;
  warnings: string[];
};

export type ImageToImageSettingsValidation = {
  settings: ImageToImageSettings;
  warnings: string[];
};

export type SketchToImageSettingsValidation = {
  settings: SketchToImageSettings;
  warnings: string[];
};

export type OutpaintSettingsValidation = {
  settings: OutpaintSettings;
  warnings: string[];
};

export type StyleReferenceSettingsValidation = {
  settings: StyleReferenceSettings;
  warnings: string[];
};

export type ComfyObjectInfoResponse = Record<
  string,
  {
    input?: {
      required?: {
        [inputName: string]: unknown;
      };
      // ComfyUI's own required/optional split, which is about what the node
      // will run without -- not about what OpenLayer depends on. A preset that
      // wires an input the node declares optional still needs it to exist, so
      // the setup check reads both. InpaintCropImproved declares `mask`
      // optional and OpenLayer's whole inpaint contract rides on it.
      optional?: {
        [inputName: string]: unknown;
      };
    };
  }
>;

export type ComfyQueueResponse = {
  queue_running?: unknown[];
  queue_pending?: unknown[];
};
