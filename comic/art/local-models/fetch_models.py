"""Download the trial models into a ComfyUI folder. Standard library only; resumes; checks SHA-256.
Usage: python fetch_models.py C:\\path\\to\\ComfyUI
"""
import hashlib, os, sys, time, urllib.request, urllib.error

HF = "https://huggingface.co/"
FILES = [  # (repo, path in repo, folder under models/)
    ("Comfy-Org/z_image_turbo", "split_files/diffusion_models/z_image_turbo_bf16.safetensors", "diffusion_models"),
    ("Comfy-Org/z_image_turbo", "split_files/text_encoders/qwen_3_4b.safetensors", "text_encoders"),
    ("Comfy-Org/z_image_turbo", "split_files/vae/ae.safetensors", "vae"),
    ("black-forest-labs/FLUX.2-klein-4b-fp8", "flux-2-klein-4b-fp8.safetensors", "diffusion_models"),
    ("Comfy-Org/flux2-dev", "split_files/vae/flux2-vae.safetensors", "vae"),
    ("Comfy-Org/Krea-2", "diffusion_models/krea2_turbo_fp8_scaled.safetensors", "diffusion_models"),
    ("Comfy-Org/Krea-2", "text_encoders/qwen3vl_4b_fp8_scaled.safetensors", "text_encoders"),
    ("Comfy-Org/Krea-2", "vae/qwen_image_vae.safetensors", "vae"),
]

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None

def head(url):
    """Size and SHA-256 as Hugging Face lists them, read before the redirect to storage."""
    req = urllib.request.Request(url, method="HEAD")
    try:
        r = urllib.request.build_opener(NoRedirect).open(req, timeout=60)
        h = r.headers
    except urllib.error.HTTPError as e:
        if e.code not in (301, 302, 303, 307, 308):
            raise
        h = e.headers
        if "X-Linked-Etag" not in h:
            return head(urllib.request.urljoin(url, h["Location"]))
    return int(h["X-Linked-Size"]), h["X-Linked-Etag"].strip('W/"')

def sha(path):
    d = hashlib.sha256()
    with open(path, "rb") as f:
        while b := f.read(1 << 24):
            d.update(b)
    return d.hexdigest()

def fetch(repo, path, folder, root):
    url = f"{HF}{repo}/resolve/main/{path}"
    out = os.path.join(root, "models", folder, os.path.basename(path))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    size, digest = head(url)
    if os.path.exists(out) and os.path.getsize(out) == size and sha(out) == digest:
        print("have", out, flush=True)
        return
    part = out + ".part"
    for attempt in range(20):
        have = os.path.getsize(part) if os.path.exists(part) else 0
        if have >= size:
            break
        try:
            req = urllib.request.Request(url, headers={"Range": f"bytes={have}-"} if have else {})
            with urllib.request.urlopen(req, timeout=60) as r, open(part, "ab" if r.status == 206 else "wb") as f:
                while b := r.read(1 << 22):
                    f.write(b)
        except OSError as e:
            print("retry", os.path.basename(out), e, flush=True)
            time.sleep(5)
    if sha(part) != digest:
        os.remove(part)
        raise SystemExit(f"checksum mismatch: {out}")
    os.replace(part, out)
    print(f"ok {out} {size/1e9:.1f} GB", flush=True)

if __name__ == "__main__":
    bad = []
    for f in FILES:
        try:
            fetch(*f, sys.argv[1])
        except (urllib.error.URLError, OSError, KeyError, TypeError) as e:
            bad.append(f[1])
            print("FAILED", f[0], f[1], repr(e), flush=True)
    sys.exit(1 if bad else 0)
