import os, shutil
src = "/bot/PREDICTED.json"
dst_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(dst_dir, exist_ok=True)
shutil.copyfile(src, os.path.join(dst_dir, "PREDICTED.json"))
print("magic momentum bind file copied")
