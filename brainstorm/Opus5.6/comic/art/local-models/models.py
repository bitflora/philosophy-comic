"""ComfyUI API graphs for each local model, taken from the official Comfy-Org workflow templates."""

def _common(unet, clip, kind, vae, prompt):
    return {
        "unet": {"class_type": "UNETLoader", "inputs": {"unet_name": unet, "weight_dtype": "default"}},
        "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": clip, "type": kind, "device": "default"}},
        "vae": {"class_type": "VAELoader", "inputs": {"vae_name": vae}},
        "pos": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": prompt}},
        "neg": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["pos", 0]}},
    }

def _finish(g, latent, name):
    g["dec"] = {"class_type": "VAEDecode", "inputs": {"samples": latent, "vae": ["vae", 0]}}
    g["save"] = {"class_type": "SaveImage", "inputs": {"images": ["dec", 0], "filename_prefix": name}}
    return g

def _ksampler(g, model, latent_type, sampler, seed, w, h):
    g["lat"] = {"class_type": latent_type, "inputs": {"width": w, "height": h, "batch_size": 1}}
    g["ks"] = {"class_type": "KSampler", "inputs": {
        "model": model, "positive": ["pos", 0], "negative": ["neg", 0], "latent_image": ["lat", 0],
        "seed": seed, "steps": 8, "cfg": 1.0, "sampler_name": sampler, "scheduler": "simple", "denoise": 1.0}}

def zimage(prompt, seed, w, h, name):
    g = _common("z_image_turbo_bf16.safetensors", "qwen_3_4b.safetensors", "lumina2", "ae.safetensors", prompt)
    g["ms"] = {"class_type": "ModelSamplingAuraFlow", "inputs": {"model": ["unet", 0], "shift": 3.0}}
    _ksampler(g, ["ms", 0], "EmptySD3LatentImage", "res_multistep", seed, w, h)
    return _finish(g, ["ks", 0], name)

def krea2(prompt, seed, w, h, name):
    g = _common("krea2_turbo_fp8_scaled.safetensors", "qwen3vl_4b_fp8_scaled.safetensors", "krea2",
                "qwen_image_vae.safetensors", prompt)
    _ksampler(g, ["unet", 0], "EmptyLatentImage", "euler", seed, w, h)
    return _finish(g, ["ks", 0], name)

def klein4b(prompt, seed, w, h, name):
    g = _common("flux-2-klein-4b-fp8.safetensors", "qwen_3_4b.safetensors", "flux2", "flux2-vae.safetensors", prompt)
    g["lat"] = {"class_type": "EmptyFlux2LatentImage", "inputs": {"width": w, "height": h, "batch_size": 1}}
    g["noise"] = {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}}
    g["samp"] = {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "euler"}}
    g["sig"] = {"class_type": "Flux2Scheduler", "inputs": {"steps": 4, "width": w, "height": h}}
    g["guide"] = {"class_type": "CFGGuider", "inputs": {
        "model": ["unet", 0], "positive": ["pos", 0], "negative": ["neg", 0], "cfg": 1.0}}
    g["ks"] = {"class_type": "SamplerCustomAdvanced", "inputs": {
        "noise": ["noise", 0], "guider": ["guide", 0], "sampler": ["samp", 0], "sigmas": ["sig", 0],
        "latent_image": ["lat", 0]}}
    return _finish(g, ["ks", 0], name)

def klein4b_edit(prompt, seed, w, h, name, image):
    """Draw a new picture of the character in `image` (a file already uploaded to ComfyUI)."""
    g = klein4b(prompt, seed, w, h, name)
    g["img"] = {"class_type": "LoadImage", "inputs": {"image": image}}
    g["enc"] = {"class_type": "VAEEncode", "inputs": {"pixels": ["img", 0], "vae": ["vae", 0]}}
    for cond, ref in (("pos", "rpos"), ("neg", "rneg")):
        g[ref] = {"class_type": "ReferenceLatent", "inputs": {"conditioning": [cond, 0], "latent": ["enc", 0]}}
    g["guide"]["inputs"].update(positive=["rpos", 0], negative=["rneg", 0])
    return g

def krea2_edit(prompt, seed, w, h, name, images, boost=4.0, place="aligned (trained)"):
    """Krea 2 with one or two reference pictures (names already in ComfyUI's input folder; with two: scene, then person).
    Needs the comfyui-krea2edit nodes and krea2_identity_edit_v1_2 (v1.2 is under Krea's own licence; V2 may not be sold)."""
    g = krea2(prompt, seed, w, h, name)
    g["lora"] = {"class_type": "LoraLoaderModelOnly", "inputs": {
        "model": ["unet", 0], "lora_name": "krea2_identity_edit_v1_2.safetensors", "strength_model": 1.0}}
    g["pos"] = {"class_type": "Krea2EditGroundedEncode", "inputs": {
        "clip": ["clip", 0], "prompt": prompt, "grounding_px": 768, "system_prompt": ""}}
    g["patch"] = {"class_type": "Krea2EditModelPatch", "inputs": {
        "model": ["lora", 0], "vae": ["vae", 0], "target_latent": ["lat", 0], "fit_mode": "fit",
        "ref_boost": boost, "ref_boost_a": boost, "ref_position": place, "ref_position_a": place}}
    for i, (image, tail) in enumerate(zip(images, ("", "_b"))):
        g[f"img{i}"] = {"class_type": "LoadImage", "inputs": {"image": image}}
        g[f"enc{i}"] = {"class_type": "VAEEncode", "inputs": {"pixels": [f"img{i}", 0], "vae": ["vae", 0]}}
        g["pos"]["inputs"]["image" + tail] = [f"img{i}", 0]
        g["patch"]["inputs"].update({"source_latent" + tail: [f"enc{i}", 0], "source_image" + tail: [f"img{i}", 0]})
    g["ks"]["inputs"]["model"] = ["patch", 0]
    return g

def flux3(prompt, seed, w, h, name, images=()):
    """FLUX 3 Image Klein with up to 10 reference pictures, called <ref_image_0>, <ref_image_1>... in the prompt.
    Wants a full scene caption, not a short order. Outputs may be sold after review, but not used to train other models."""
    g = krea2(prompt, seed, w, h, name)
    # int8 since 1 Jan 2027, at the author's word: the same pictures as bf16, about 2.5 times as fast
    # (brainstorm/Opus5.5-b/model-trials). The bf16 file is still in ComfyUI if it's ever wanted again.
    g["unet"]["inputs"]["unet_name"] = "flux3-image-klein-int8-convrot.safetensors"
    g["clip"]["inputs"]["type"] = "flux3"
    g["vae"]["inputs"]["vae_name"] = "flux2-vae.safetensors"
    g["lat"]["class_type"] = "EmptyFlux2LatentImage"
    g["ks"]["inputs"]["steps"] = 16
    if images:
        refs = {f"images.image{i}": [f"img{i}", 0] for i in range(len(images))}
        for i, image in enumerate(images):
            g[f"img{i}"] = {"class_type": "LoadImage", "inputs": {"image": image}}
        g["refs"] = {"class_type": "ReferenceMultiLatent", "inputs": {
            "positive": ["pos", 0], "negative": ["neg", 0], "vae": ["vae", 0],
            "resolution": "resize", "resolution.megapixels": 1.0, **refs}}
        g["ks"]["inputs"].update(positive=["refs", 0], negative=["refs", 1])
    return g

MODELS = {"zimage": zimage, "klein4b": klein4b, "krea2": krea2}
EDITORS = {"klein4b-edit": klein4b_edit}
