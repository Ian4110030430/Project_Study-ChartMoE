from huggingface_hub import snapshot_download

snapshot_download(
    repo_id="internlm/internlm-xcomposer2-vl-1_8b",
    local_dir=".chartmoe/train/ckpt/internlm-xcomposer2-vl-1_8b",
    resume_download=True,
    max_workers=4
)