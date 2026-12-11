# Thin extension of runpod/worker-comfyui:
# - ComfyUI pinned to v0.48.0 (newer nodes than the base image ships)
# - cleans inputs, outputs and history after every job (handler.py)
# Contains no models and no credentials; models are read at runtime from the network volume (/runpod-volume/models).
FROM runpod/worker-comfyui:5.10.0-base-cuda12.8.1
ENV COMFY_LOG_LEVEL=INFO
ADD https://github.com/Comfy-Org/ComfyUI/archive/refs/tags/v0.48.0.tar.gz /tmp/comfyui.tar.gz
RUN rm -rf /comfyui \
 && mkdir -p /comfyui \
 && tar -xzf /tmp/comfyui.tar.gz -C /comfyui --strip-components=1 \
 && rm /tmp/comfyui.tar.gz \
 && mkdir -p /comfyui/input /comfyui/output /comfyui/temp /comfyui/custom_nodes \
 && pip install --no-cache-dir -r /comfyui/requirements.txt
COPY extra_model_paths.yaml /comfyui/extra_model_paths.yaml
RUN mv /handler.py /handler_orig.py
COPY handler.py /handler.py
