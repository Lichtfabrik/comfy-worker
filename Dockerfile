# Thin extension of runpod/worker-comfyui: cleans inputs, outputs and history after every job.
# Contains no models and no credentials; models are read at runtime from a network volume.
FROM runpod/worker-comfyui:5.10.0-base-cuda12.8.1
ENV COMFY_LOG_LEVEL=INFO
RUN mv /handler.py /handler_orig.py
COPY handler.py /handler.py
