"""Download the models for the trials of 1 Jan 2027 into ComfyUI's models folder.
Uses huggingface_hub and the Hugging Face login already on this PC (FLUX 3 is gated: accept its licence first).
Usage: <ComfyUI>\\.venv\\Scripts\\python.exe fetch.py C:\\path\\to\\ComfyUI
"""
import os, sys
from huggingface_hub import hf_hub_download

FILES = [  # (repo, path in repo, folder under models/)
    # FLUX 3 Klein: smaller builds of the model the author chose, and its prompt upsampler
    ("black-forest-labs/flux-3-image-klein-comfy", "diffusion_models/flux3-image-klein-int8-convrot.safetensors", "diffusion_models"),
    ("black-forest-labs/flux-3-image-klein-comfy", "diffusion_models/flux3-image-klein-nvfp4.safetensors", "diffusion_models"),
    ("black-forest-labs/flux-3-image-klein-comfy", "text_encoders/qwen3.5_9b_flux3_prompt_upsampler_w4a8.safetensors", "text_encoders"),
    ("black-forest-labs/flux-3-image-klein-comfy", "workflows/flux3_klein_int8_mi2i.json", "_workflows"),
    ("black-forest-labs/flux-3-image-klein-comfy", "workflows/flux3_klein_int8_t2i.json", "_workflows"),
    ("black-forest-labs/flux-3-image-klein-comfy", "workflows/README.md", "_workflows"),
    # Qwen-Image-Edit-2511 (Apache 2.0), with the 8-step Lightning LoRA
    ("Comfy-Org/Qwen-Image-Edit", "split_files/diffusion_models/qwen_image_edit_2511_fp8mixed.safetensors", "diffusion_models"),
    ("Comfy-Org/Qwen-Image", "split_files/text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors", "text_encoders"),
    ("lightx2v/Qwen-Image-Edit-2511-Lightning", "Qwen-Image-Edit-2511-Lightning-8steps-V1.0-bf16.safetensors", "loras"),
    # SeedVR2 upscaler (Apache 2.0)
    ("Comfy-Org/SeedVR2", "diffusion_models/seedvr2_7b_int8_convrot.safetensors", "diffusion_models"),
    ("Comfy-Org/SeedVR2", "diffusion_models/seedvr2_3b_int8_convrot.safetensors", "diffusion_models"),
    ("Comfy-Org/SeedVR2", "vae/seedvr2_ema_vae_fp16.safetensors", "vae"),
]

def main(root):
    incoming = os.path.join(root, "models", "_incoming")
    bad = []
    for repo, path, folder in FILES:
        out = os.path.join(root, "models", folder, os.path.basename(path))
        if os.path.exists(out):
            print("have", out, flush=True)
            continue
        try:
            got = hf_hub_download(repo, path, local_dir=incoming)
        except Exception as e:
            bad.append(path)
            print("FAILED", repo, path, repr(e), flush=True)
            continue
        os.makedirs(os.path.dirname(out), exist_ok=True)
        os.replace(got, out)
        print(f"ok {out} {os.path.getsize(out) / 1e9:.1f} GB", flush=True)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main(sys.argv[1])
