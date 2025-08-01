# Development Setup - Next Steps

## ✅ COMPLETED INSTALLATIONS

**Core Development Environment:**
- WSL (Ubuntu) - ✅ Already configured
- Node.js v24.4.1 - ✅ Installed  
- GitHub CLI v2.76.2 - ✅ Installed
- Python 3.12.10 - ✅ Installed
- Arduino CLI v1.2.2 - ✅ Installed
- Ollama v0.10.1 - ✅ Installed
- **CUDA Toolkit v12.9 - ✅ Installed** 🎉 **NEW!**

**Development Tools:**
- Git v2.50.1 - ✅ Already working
- Docker v28.3.2 - ✅ Already working
- VS Code - ✅ Already working
- Miniconda3 py313_25.5.1-1 - ✅ Installed

## 🔄 IMMEDIATE NEXT STEPS

### 1. Restart Terminal
**Why:** Node.js installation updated the PATH, need fresh terminal session.
```bash
# Close current terminal and open new one
# Or refresh environment variables
refreshenv  # if using chocolatey
```

### 2. Verify All Installations
```bash
# Check versions
node --version
npm --version
python --version
gh --version
conda --version
arduino-cli version
ollama --version
```

### 3. Install MCP Servers
```bash
# Install Model Context Protocol servers
npm install -g @modelcontextprotocol/server-filesystem
npm install -g @modelcontextprotocol/server-github
npm install -g @modelcontextprotocol/server-postgres
npm install -g @modelcontextprotocol/server-brave-search
npm install -g @modelcontextprotocol/server-puppeteer
```

### 4. Configure Development Environment

#### GitHub CLI Authentication
```bash
gh auth login
gh extension install github/gh-copilot
```

#### Arduino CLI Setup
```bash
arduino-cli config init
arduino-cli core update-index
arduino-cli core install arduino:avr
arduino-cli core install esp32:esp32
```

#### Create Development Directory Structure
```bash
mkdir -p /c/Development/{Web,Python,ML,Arduino,IoT,Projects}
cd /c/Development
```

### 5. Python ML Environment Setup
```bash
# Create conda environment for ML
conda create -n pytorch python=3.11
conda activate pytorch

# Install PyTorch with CUDA support (now that CUDA is installed!)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

# Essential ML packages
pip install jupyter pandas numpy matplotlib seaborn scikit-learn
pip install transformers datasets accelerate
pip install gradio streamlit

# Verify CUDA is available in PyTorch
python -c "import torch; print(f'CUDA available: {torch.cuda.is_available()}'); print(f'CUDA devices: {torch.cuda.device_count()}')"
```

### 6. Download Local LLM Models
```bash
# Download some base models with Ollama
ollama pull llama2
ollama pull codellama
ollama pull mistral

# Test Ollama
ollama run llama2 "Hello, how are you?"
```

### 7. Install VS Code Extensions
```bash
# Essential extensions
code --install-extension ms-python.python
code --install-extension ms-vscode.cpptools
code --install-extension ms-vscode-remote.remote-wsl
code --install-extension GitHub.copilot
code --install-extension ms-toolsai.jupyter
code --install-extension ms-vscode.cmake-tools
```

## 📋 OPTIONAL INSTALLATIONS

### GNU Radio (for SDR development)
```bash
# In WSL
sudo apt update
sudo apt install gnuradio gnuradio-dev gqrx-sdr rtl-sdr
```

### CUDA Toolkit (if you have NVIDIA GPU)
```bash
# If you want GPU acceleration later
winget install NVIDIA.CUDA
```

### LM Studio (alternative to Ollama)
```bash
winget install LMStudio.LMStudio
```

## 🎯 DEVELOPMENT MODE SETUP

After completing the above, you can use the development mode switchers from `development-modes.md`:

```powershell
# Add to PowerShell profile
function Set-WebMode {
    Set-Location "C:\Development\Web"
    code .
}

function Set-MLMode {
    conda activate pytorch
    Set-Location "C:\Development\ML"
    jupyter lab
}
```

## ✅ SUCCESS CRITERIA

Your development environment will be complete when you can:

1. **Run Node.js projects**: `npm --version` works
2. **Execute Python scripts**: `python --version` works  
3. **Use GitHub CLI**: `gh --version` works
4. **Access local LLMs**: `ollama run llama2` works
5. **Arduino development**: `arduino-cli version` works
6. **ML development**: `conda activate pytorch` works
7. **MCP servers**: All npm packages install successfully

## 🚀 READY FOR DEVELOPMENT

Once complete, you'll have a world-class development environment supporting:
- Multi-language development (Web, Python, C++, Arduino)
- AI/ML model development and training
- Local LLM capabilities with Ollama
- IoT/Arduino development
- Containerized development with Docker
- Enhanced AI assistance through MCP servers
