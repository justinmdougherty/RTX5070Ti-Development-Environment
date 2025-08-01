# AI Coding Agent Instructions - Development Setup System

## Project Overview

This is a comprehensive development environment setup system designed for multi-language, AI/ML, IoT, and local LLM development on Windows with WSL integration. The system provides structured installation scripts, development mode configurations, and AI assistant prompts for rapid environment provisioning.

## Key Architecture Patterns

### Multi-Mode Development Environment

- **Mode-based organization**: Each development discipline (Web, Python, AI/ML, IoT, GNU Radio) has dedicated configuration in `development-modes.md`
- **Cross-platform approach**: Windows PowerShell commands with WSL Ubuntu for Linux-specific tools
- **Environment isolation**: Conda environments for Python/ML, npm for Node.js, separate Arduino CLI setup

### MCP Server Integration

The system integrates Model Context Protocol servers for enhanced AI capabilities:

- **Filesystem operations**: `@modelcontextprotocol/server-filesystem`
- **GitHub integration**: `@modelcontextprotocol/server-github`
- **Database access**: `@modelcontextprotocol/server-postgres`
- **Web automation**: `@modelcontextprotocol/server-puppeteer`
- **Search capabilities**: `@modelcontextprotocol/server-brave-search`

## Essential Workflows

### Installation Pattern

All installations follow the `development-setup-instructions.md` structure:

1. Package manager setup (Chocolatey/Winget)
2. Core tools installation with verification commands
3. Configuration with specific version pinning for stability
4. WSL setup for Linux-based development tools

### Development Mode Switching

Use PowerShell functions from `development-modes.md`:

```powershell
function Set-WebMode { Set-Location "C:\Development\Web"; code . }
function Set-MLMode { conda activate pytorch; Set-Location "C:\Development\ML"; jupyter lab }
```

### AI Assistant Integration

Structured prompts in `development-prompts.md` for:

- Code review with security/performance focus
- Architecture planning with technology stack recommendations
- Debugging with context-aware error analysis
- Model development with dataset-specific guidance

## Project-Specific Conventions

### File Organization

- **Setup instructions**: `development-setup-instructions.md` - Sequential installation commands
- **Mode configurations**: `development-modes.md` - Environment-specific setups
- **AI prompts**: `development-prompts.md` - Structured assistant interactions
- **Checklist tracking**: `Untitled-1` - Installation progress tracking

### Technology Stack Decisions

- **Windows-first**: PowerShell commands with WSL for Linux compatibility
- **Conda over venv**: For Python ML environments due to CUDA dependencies
- **CLI-focused**: Arduino CLI, GitHub CLI, direct command-line tools
- **Local-first AI**: Ollama and LM Studio for offline LLM capabilities

### Environment Management Strategy

- **GPU acceleration**: CUDA toolkit with PyTorch CUDA builds
- **Version pinning**: Specific versions for stability (Python 3.11, CUDA 12.1)
- **Multi-runtime**: Node.js, Python, Arduino, GNU Radio in parallel

## Integration Points

### WSL Bridge Pattern

Commands transition between Windows PowerShell and WSL Ubuntu:

```powershell
# Windows setup
winget install Python.Python.3.12
# WSL continuation
wsl && sudo apt install python3-dev
```

### MCP Server Communication

AI assistants access development environment through standardized MCP interfaces rather than direct file system access.

### Cross-Language Dependencies

- Arduino projects may integrate with Python for data analysis
- Web frontends connect to FastAPI/Django backends
- ML models deploy through Docker containers

## Critical Developer Knowledge

### GPU Development Setup

CUDA toolkit installation requires specific PyTorch index:

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

### Arduino CLI Workflow

Must initialize and update indices before library installation:

```bash
arduino-cli config init && arduino-cli core update-index
```

### Local LLM Operations

Ollama models pulled with specific naming: `ollama pull llama2`, `ollama pull codellama`

When modifying this system, maintain the structured approach of separate instruction files and preserve the mode-based development workflow. Always test cross-platform compatibility between Windows and WSL environments.
