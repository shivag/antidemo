from huggingface_hub import list_repo_files, hf_hub_download
import os

repo_id = "google/timesfm-1.0-200m"

print(f"🔍 Listing files in {repo_id}...")
try:
    files = list_repo_files(repo_id)
    print("Found files:", files)
    
    if "torch_model.ckpt" in files:
        print("✅ torch_model.ckpt found! Downloading...")
        path = hf_hub_download(repo_id, "torch_model.ckpt")
        print(f"⬇️ Downloaded to: {path}")
    else:
        print("❌ torch_model.ckpt NOT found in repo!")
        # maybe it's in a subdirectory or different branch?
        
except Exception as e:
    print(f"❌ Error: {e}")
