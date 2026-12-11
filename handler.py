"""Wrapper around the original worker-comfyui handler.

After every job (also on errors) uploaded inputs, generated outputs, temp files and the ComfyUI history are
deleted, so no images stay on the worker.
"""
import glob
import os
import shutil
import urllib.request

import runpod

import handler_orig

FOLDERS = ("/comfyui/input", "/comfyui/output", "/comfyui/temp")
COMFY = "http://" + os.environ.get("COMFY_HOST", "127.0.0.1:8188")


def cleanup():
    removed, failed = 0, 0
    for folder in FOLDERS:
        for path in glob.glob(os.path.join(folder, "*")):
            try:
                if os.path.isdir(path) and not os.path.islink(path):
                    shutil.rmtree(path)
                else:
                    os.remove(path)
                removed += 1
            except OSError:
                failed += 1
    left = sum(len(glob.glob(os.path.join(f, "*"))) for f in FOLDERS)
    print(f"comfy-worker - cleanup: removed {removed}, failed {failed}, left {left}", flush=True)
    try:  # drop file names and prompts from ComfyUI's in-memory history
        req = urllib.request.Request(COMFY + "/history", data=b'{"clear": true}', method="POST",
                                     headers={"Content-Type": "application/json"})
        urllib.request.urlopen(req, timeout=5).close()
    except Exception:
        pass


def handler(job):
    try:
        return handler_orig.handler(job)
    finally:
        cleanup()


if __name__ == "__main__":
    cleanup()
    print("comfy-worker - Starting handler (cleanup after every job)...", flush=True)
    runpod.serverless.start({"handler": handler})
