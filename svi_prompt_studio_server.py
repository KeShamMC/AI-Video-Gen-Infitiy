#!/usr/bin/env python3
"""
SVI PromptCraft Studio Server
A light-weight Flask server that serves the SVI PromptCraft Studio interface
and integrates with the local Stable-Video-Infinity repository to save configurations and shell scripts.
"""

import os
import json
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

# Base workspace and SVI folders
WORKSPACE_ROOT = "/home/user"
SVI_REPO_DIR = os.path.join(WORKSPACE_ROOT, "Stable-Video-Infinity")

@app.route('/')
def index():
    """Serve the main SVI PromptCraft GUI."""
    return send_from_directory(WORKSPACE_ROOT, 'index.html')

@app.route('/api/save_config', methods=['POST'])
def save_config():
    """
    Save the user's SVI Prompt Stream configuration and generate 
    a ready-to-run shell script in the Stable-Video-Infinity repo.
    """
    try:
        data = request.json
        if not data:
            return jsonify({"status": "error", "message": "No data received"}), 400
        
        # Ensure directories exist
        os.makedirs(SVI_REPO_DIR, exist_ok=True)
        
        # 1. Save JSON Configuration
        json_filename = "svi_promptcraft_config.json"
        json_filepath = os.path.join(SVI_REPO_DIR, json_filename)
        with open(json_filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
            
        # 2. Build and save Shell Script
        sh_filename = "run_svi_promptcraft.sh"
        sh_filepath = os.path.join(SVI_REPO_DIR, sh_filename)
        
        mode = data.get('model_mode', 'film')
        steps = data.get('num_steps', 50)
        cfg = data.get('cfg_scale', 5.0)
        clips = data.get('num_clips', 5)
        base_seed = data.get('starting_seed', 42)
        seed_strategy = data.get('seed_strategy', 'prime')
        
        ref_pad_num = "-1" if mode == 'shot' else "0"
        lora_filename = "svi-shot.safetensors" if mode == 'shot' else "svi-film.safetensors"
        
        # Special logic to select correct lora based on other modes
        if mode == 'tom':
            lora_filename = "svi-tom.safetensors"
        elif mode == 'talk':
            lora_filename = "svi-talk.safetensors"
        elif mode == 'dance':
            lora_filename = "svi-dance.safetensors"
            
        sh_content = f"""#!/bin/bash
# ======================================================================
# Stable Video Infinity - Auto-generated Prompt Stream Runner
# Created by SVI PromptCraft Studio
# ======================================================================

# Check if environment is activated, otherwise warning
if ! command -v python &> /dev/null; then
    echo "⚠️ Python not detected. Please activate your SVI conda environment first:"
    echo "  conda activate svi"
fi

echo "🚀 Starting Stable Video Infinity generation with PromptCraft settings..."
echo "🎬 Model Mode: {mode.upper()}"
echo "🎞️ Clips count: {clips} (Total duration: {clips * 5}s)"
echo "🔧 Sampling steps: {steps} | CFG: {cfg}"

python test_svi.py \\
    --dit_root "./weights/Wan2.1-I2V-14B-480P/" \\
    --extra_module_root "./weights/Stable-Video-Infinity/version-1.0/{lora_filename}" \\
    --output "videos/svi_promptcraft_output/" \\
    --ref_pad_num {ref_pad_num} \\
    --cfg_scale_text {cfg} \\
    --num_motion_frames {"1" if mode == 'shot' else "5"} \\
    --num_clips {clips} \\
    --num_steps {steps} \\
    --seed {base_seed} \\
    --seed_times {"17" if seed_strategy == "prime" else "42"} \\
    --prompt_path "./{json_filename}"

echo "🏆 Generation complete! Output saved in: Stable-Video-Infinity/videos/svi_promptcraft_output/"
"""
        
        with open(sh_filepath, 'w', encoding='utf-8') as f:
            f.write(sh_content)
            
        # Make the shell script executable
        os.chmod(sh_filepath, 0o755)
        
        return jsonify({
            "status": "success",
            "json_path": f"Stable-Video-Infinity/{json_filename}",
            "sh_path": f"Stable-Video-Infinity/{sh_filename}"
        })
        
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    # Run the Flask app on localhost, port 5000
    print("🎬 Starting SVI PromptCraft Studio Backend on http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)
