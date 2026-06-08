# 🎨 SVI PromptCraft Studio

Welcome to **SVI PromptCraft Studio**—the ultimate, highly optimized interactive Prompt Suite and Director's Terminal designed specifically for **Stable Video Infinity (SVI)**!

This GUI was built to address the exact characteristics and guidelines of SVI, with a primary focus on **prompting with advanced parameters** in a simple, cool, and highly functional interface.

---

## 🚀 Key Features

### 1. **AI Prompt Stream Builder ("Prompting is Main")**
*   **The No-Story Rule**: Converts any basic concept (e.g. *"A car speeding through canyon at dusk"*) into a sequence of **hyper-detailed, clinical, and physical descriptions** (targetting SVI-optimal verbosity).
*   **Physics-Centric Elements**: Inject details like thermal heat shimmers, aerodynamic wake/dust, Fresnel shifting specular glimmers, and material elasticities to keep the SVI model physically grounded.
*   **Continuous Temporal Flow**: Ensures that the starting state of clip $X$ matches the ending state of clip $X-1$ perfectly without scene cuts, fades, or color drift.
*   **Camera Dynamics Selector**: Inject custom camera tracking presets (Locked-on rigid tracker, Sweeping orbit, Dolly zoom, etc.) directly into the prompt templates.

### 2. **Advanced Option Control Center**
*   **SVI Sub-Models**: Toggle and dynamically load defaults for **SVI-Film**, **SVI-Shot**, **SVI-Tom&Jerry** (cartoon physics), **SVI-Talk** (audio lip-sync with wav2vec2 inputs), and **SVI-Dance** (DWPose skeleton control).
*   **Seed Strategy Management**: Select **Prime Rotation** (adding offset prime numbers like 17, 19, 23 to successive seeds) to completely eliminate repeating pattern drift—as recommended by top SVI researchers.
*   **Bidirectional Error Recycling Slider**: Control the exact percentage of spatial error residuals fed back into the flow-matching loop.

### 3. **Interactive Simulation & Bidirectional Heatmap**
*   **Procedural Render Canvas**: Generates real-time visual procedural animations matching your core theme (e.g. flying cyber falcon, drifting racecar, bioluminescent jellyfish) right inside the web interface.
*   **Error Recycling Heatmap**: A live Canvas grid showing spatial error corrections running in real-time, flashing and stabilizing as individual 5-second clips are synthesized.
*   **Director's Terminal Logs**: Live scrolling pipeline logs showing VAE warmth, LoRA integration, flow matching steps, and error bank correction percentages.

### 4. **Instant Multi-Format Export**
*   **JSON Config**: Download the exact prompt stream and seed structure mapped to SVI scripts.
*   **Shell Script Runner**: Generates the exact command-line command (`python test_svi.py ...`) with customized args matching your exact selections.
*   **Python Inference Script**: Generates clean PyTorch-ready code.

---

## 🖥️ How to Use It

### **Mode 1: Static Browser Preview (Recommended for Arena AI)**
1. In your workspace file tree, click on `index.html`.
2. The file will load instantly in your in-app preview panel.
3. You can use **all interactive elements**, expand prompts, run the visual simulation, adjust sliders, and export configurations offline!

### **Mode 2: Live Backend Server**
We have launched a live background Flask server in your environment.
*   It runs on: `http://localhost:5000`
*   When you click **"Save Config to Workspace"** inside the GUI, the Flask backend automatically writes:
    1. `Stable-Video-Infinity/svi_promptcraft_config.json` (Your customized prompt stream & parameters)
    2. `Stable-Video-Infinity/run_svi_promptcraft.sh` (The shell script to execute the generation)
*   You can run this on any GPU server (e.g. A100/H100) with:
    ```bash
    cd Stable-Video-Infinity
    bash run_svi_promptcraft.sh
    ```

---

## 📁 File Structure Created
*   `/home/user/index.html` (The full static frontend app)
*   `/home/user/svi_prompt_studio_server.py` (The Python Flask backend server)
*   `/home/user/Stable-Video-Infinity/prompt_studio.html` (Copy inside the repository)
*   `/home/user/Stable-Video-Infinity/prompt_studio_server.py` (Copy inside the repository)

Enjoy crafting endless, high-fidelity, infinite-length videos with **SVI PromptCraft Studio**! 🎬🍿
