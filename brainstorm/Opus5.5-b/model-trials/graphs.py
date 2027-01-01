"""ComfyUI API graphs for the trials of 1 Jan 2027, from the official templates that ship with ComfyUI 0.50
(image_flux3_klein_distilled_t2i / _image_edit, image_qwen_image_edit_2511, utility_seedvr2_7b_int8_upscale_image).
Reference and input pictures are names already uploaded to ComfyUI's input folder."""
import json

FLUX3 = {"bf16": "flux3-image-klein-bf16.safetensors",
         "int8": "flux3-image-klein-int8-convrot.safetensors",
         "nvfp4": "flux3-image-klein-nvfp4.safetensors"}
UPSAMPLER = "qwen3.5_9b_flux3_prompt_upsampler_w4a8.safetensors"

# The system prompt of the official FLUX 3 Klein edit template, word for word (its upsampler sees the references).
UPSAMPLE_EDIT = open(__file__[:-len("graphs.py")] + "upsample_edit.txt", encoding="utf-8").read().strip()


def layout(prompt, boxes):
    """What Flux3LayoutPrompt does: the prompt, then a table of boxes. Each box: (desc, [ymin, xmin, ymax, xmax] in 0..1000).
    Cite box N in the prompt as <obj_N>."""
    rows = [{"id": f"obj_{i + 1}", "bbox": b, "desc": d} for i, (d, b) in enumerate(boxes)]
    return f"{prompt.rstrip()} {json.dumps(rows, ensure_ascii=False)}" if rows else prompt


def flux3(prompt, seed, w, h, name, images=(), variant="bf16", upsample=False, mp=1.0, steps=16):
    """FLUX 3 Image Klein (distilled), as in Opus5.6's models.py, with the model file chosen by `variant`.
    upsample: the prompt is first rewritten by the FLUX 3 prompt upsampler, which sees the reference pictures.
    The rewritten prompt comes back as the output of node "said"."""
    g = {
        "unet": {"class_type": "UNETLoader", "inputs": {"unet_name": FLUX3[variant], "weight_dtype": "default"}},
        "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_4b_fp8_scaled.safetensors", "type": "flux3", "device": "default"}},
        "vae": {"class_type": "VAELoader", "inputs": {"vae_name": "flux2-vae.safetensors"}},
        "lat": {"class_type": "EmptyFlux2LatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}},
    }
    for i, image in enumerate(images):
        g[f"img{i}"] = {"class_type": "LoadImage", "inputs": {"image": image}}
    text = prompt
    if upsample:
        g["up"] = {"class_type": "CLIPLoader", "inputs": {"clip_name": UPSAMPLER, "type": "flux3", "device": "default"}}
        gen = {"clip": ["up", 0], "prompt": prompt, "system_prompt": UPSAMPLE_EDIT, "max_length": 3584,
               "sampling_mode": "on", "sampling_mode.temperature": 1.0, "sampling_mode.top_k": 1,
               "sampling_mode.top_p": 0.95, "sampling_mode.min_p": 0.0, "sampling_mode.repetition_penalty": 1.05,
               "sampling_mode.presence_penalty": 0.0, "sampling_mode.seed": seed}
        if images:
            g["batch"] = {"class_type": "BatchImagesNode", "inputs": {f"images.image{i}": [f"img{i}", 0] for i in range(len(images))}}
            gen["images.image1"] = ["batch", 0]
        g["gen"] = {"class_type": "TextGenerateV2", "inputs": gen}
        g["said"] = {"class_type": "PreviewAny", "inputs": {"source": ["gen", 0]}}
        text = ["gen", 0]
    g["pos"] = {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": text}}
    g["neg"] = {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["pos", 0]}}
    pos, neg = ["pos", 0], ["neg", 0]
    if images:
        g["refs"] = {"class_type": "ReferenceMultiLatent", "inputs": {
            "positive": pos, "negative": neg, "vae": ["vae", 0], "resolution": "resize", "resolution.megapixels": mp,
            **{f"images.image{i}": [f"img{i}", 0] for i in range(len(images))}}}
        pos, neg = ["refs", 0], ["refs", 1]
    g["ks"] = {"class_type": "KSampler", "inputs": {
        "model": ["unet", 0], "positive": pos, "negative": neg, "latent_image": ["lat", 0], "seed": seed,
        "steps": steps, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple", "denoise": 1.0}}
    g["dec"] = {"class_type": "VAEDecode", "inputs": {"samples": ["ks", 0], "vae": ["vae", 0]}}
    g["save"] = {"class_type": "SaveImage", "inputs": {"images": ["dec", 0], "filename_prefix": name}}
    return g


def qwen_edit(prompt, seed, name, images, lightning=True):
    """Qwen-Image-Edit-2511 (fp8mixed), one to three pictures; the first is the one edited, and sets the size.
    lightning: the 8-step LoRA at CFG 1; otherwise 40 steps at CFG 4, as in the template."""
    g = {
        "unet": {"class_type": "UNETLoader", "inputs": {"unet_name": "qwen_image_edit_2511_fp8mixed.safetensors", "weight_dtype": "default"}},
        "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen_2.5_vl_7b_fp8_scaled.safetensors", "type": "qwen_image", "device": "default"}},
        "vae": {"class_type": "VAELoader", "inputs": {"vae_name": "qwen_image_vae.safetensors"}},
        "ms": {"class_type": "ModelSamplingAuraFlow", "inputs": {"model": ["unet", 0], "shift": 3.1}},
        "norm": {"class_type": "CFGNorm", "inputs": {"model": ["ms", 0], "strength": 1.0}},
    }
    model = ["norm", 0]
    if lightning:
        g["lora"] = {"class_type": "LoraLoaderModelOnly", "inputs": {
            "model": model, "lora_name": "Qwen-Image-Edit-2511-Lightning-8steps-V1.0-bf16.safetensors", "strength_model": 1.0}}
        model = ["lora", 0]
    for i, image in enumerate(images):
        g[f"img{i}"] = {"class_type": "LoadImage", "inputs": {"image": image}}
    g["scale"] = {"class_type": "FluxKontextImageScale", "inputs": {"image": ["img0", 0]}}
    pics = {"image1": ["scale", 0], **{f"image{i + 1}": [f"img{i}", 0] for i in range(1, len(images))}}
    for key, text in (("pos", prompt), ("neg", "")):
        g[key + "0"] = {"class_type": "TextEncodeQwenImageEditPlus", "inputs": {"clip": ["clip", 0], "vae": ["vae", 0], "prompt": text, **pics}}
        g[key] = {"class_type": "FluxKontextMultiReferenceLatentMethod", "inputs": {"conditioning": [key + "0", 0], "reference_latents_method": "index_timestep_zero"}}
    g["enc"] = {"class_type": "VAEEncode", "inputs": {"pixels": ["scale", 0], "vae": ["vae", 0]}}
    g["ks"] = {"class_type": "KSampler", "inputs": {
        "model": model, "positive": ["pos", 0], "negative": ["neg", 0], "latent_image": ["enc", 0], "seed": seed,
        "steps": 8 if lightning else 40, "cfg": 1.0 if lightning else 4.0, "sampler_name": "euler", "scheduler": "simple", "denoise": 1.0}}
    g["dec"] = {"class_type": "VAEDecode", "inputs": {"samples": ["ks", 0], "vae": ["vae", 0]}}
    g["save"] = {"class_type": "SaveImage", "inputs": {"images": ["dec", 0], "filename_prefix": name}}
    return g


def seedvr2(image, name, scale=2.0, size="7b", seed=1, colour="lab"):
    """SeedVR2 upscale of one picture: Lanczos to the new size, then one step that restores detail."""
    g = {
        "img": {"class_type": "LoadImage", "inputs": {"image": image}},
        "unet": {"class_type": "UNETLoader", "inputs": {"unet_name": f"seedvr2_{size}_int8_convrot.safetensors", "weight_dtype": "default"}},
        "vae": {"class_type": "VAELoader", "inputs": {"vae_name": "seedvr2_ema_vae_fp16.safetensors"}},
        "big": {"class_type": "ImageScaleBy", "inputs": {"image": ["img", 0], "upscale_method": "lanczos", "scale_by": scale}},
        "pre": {"class_type": "SeedVR2Preprocess", "inputs": {"resized_images": ["big", 0]}},
        "enc": {"class_type": "VAEEncode", "inputs": {"pixels": ["pre", 0], "vae": ["vae", 0]}},
        "cond": {"class_type": "SeedVR2Conditioning", "inputs": {"model": ["unet", 0], "vae_conditioning": ["enc", 0]}},
        "ks": {"class_type": "KSampler", "inputs": {
            "model": ["unet", 0], "positive": ["cond", 0], "negative": ["cond", 1], "latent_image": ["enc", 0], "seed": seed,
            "steps": 1, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple", "denoise": 1.0}},
        "dec": {"class_type": "VAEDecode", "inputs": {"samples": ["ks", 0], "vae": ["vae", 0]}},
        "post": {"class_type": "SeedVR2PostProcessing", "inputs": {"images": ["dec", 0], "original_resized_images": ["big", 0], "color_correction_method": colour}},
        "save": {"class_type": "SaveImage", "inputs": {"images": ["post", 0], "filename_prefix": name}},
    }
    return g


def lanczos(image, name, scale=2.0):
    """The plain upscale SeedVR2 is compared against."""
    return {
        "img": {"class_type": "LoadImage", "inputs": {"image": image}},
        "big": {"class_type": "ImageScaleBy", "inputs": {"image": ["img", 0], "upscale_method": "lanczos", "scale_by": scale}},
        "save": {"class_type": "SaveImage", "inputs": {"images": ["big", 0], "filename_prefix": name}},
    }
