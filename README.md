# 🔮 Qwen-CLI

[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Made with Hugging Face](https://img.shields.io/badge/Made%20for-%F0%9F%A4%97%20Hugging%20Face%20Models-yellow)](https://huggingface.co)

**Qwen-CLI** is a lightweight command-line tool to chat with [Qwen 2.5](https://huggingface.co/Qwen) (and *any other Hugging Face model*).

---

## ⚡ Features

- 🗣️ Talk to **Qwen** and any Hugging Face Inference API model
- 📡 Support for **custom inference endpoints**
- 🎨 Pretty output with [rich](https://github.com/Textualize/rich)
- 🔑 Easy setup with `.env` or `huggingface-cli login`

---

## 🚀 Installation

Clone & install:

```bash
git clone https://github.com/plunkzy/qwen-cli
cd qwen-cli
pip install .
```

Or install globally with [`pipx`](https://pypa.github.io/pipx/):

```bash
pipx install .
```

### 🪟 Windows setup

If `qwen-cli` is not recognized, make sure to add Python Scripts to your PATH:

```
C:\Users\User\AppData\Roaming\Python\Python311\Scripts
```

Or simply run:

```bash
python -m qwen_cli -p "Hello from Windows!"
```

---

## 🔑 Getting Your Hugging Face Token

1. Go to [Hugging Face settings → Access Tokens](https://huggingface.co/settings/tokens)  
2. Click **New Token**, give it a name (e.g. `qwen-cli`) and give it Inference access
3. Copy it 🎉  

Then either:

- Run `huggingface-cli login` and paste it, **or**
- Put it in a `.env` file:

```
HUGGINGFACEHUB_API_TOKEN=your_token_here
```

---

## 💡 Usage Examples

```bash
# Basic chat
qwen-cli -p "Explain the history of Smolensk in simple terms"

# Pipe from STDIN
echo "Write a haiku about Smolensk" | qwen-cli

# Use another model
qwen-cli -p "Summarize: Smolensk is an old Russian city with rich history and culture" -m meta-llama/Llama-3.1-8B-Instruct

# Stream response token by token
qwen-cli -p "Tell me a fairy tale set in Smolensk" --stream

# Full JSON output
qwen-cli -p "Give me structured output: list 3 famous landmarks in Smolensk as JSON" --json
```

---

## 📂 Project structure

```text
qwen-cli/
 ├─ qwen_cli/          # Main package
 │   ├─ __init__.py    # Package metadata
 │   ├─ __main__.py    # Entry point for `python -m qwen_cli`
 │   └─ cli.py         # CLI implementation
 ├─ pyproject.toml     # Build config
 ├─ .env.example       # Example .env file
 ├─ README.md          # Documentation
 ├─ LICENSE            # MIT license
 └─ .gitignore         # Ignore cache, venv, build artifacts
```

---

## 🛠 Options

```bash
qwen-cli --help
```

Key flags:

| Option              | Description                            | Default                  | Required |
|---------------------|----------------------------------------|--------------------------|----------|
| `-p, --prompt`      | User prompt (or read from STDIN)       | —                        | ✅        |
| `-s, --system`      | Optional system message (role=system)  | —                        | ❌        |
| `-m, --model`       | HF model name                          | Qwen/Qwen2.5-7B-Instruct | ❌        |
| `--endpoint`        | Custom Inference Endpoint URL          | —                        | ❌        |
| `-n, --max-tokens`  | Maximum number of tokens               | 512                      | ❌        |
| `-t, --temperature` | Sampling temperature                   | 0.7                      | ❌        |
| `--top-p`           | Nucleus sampling parameter             | 0.95                     | ❌        |
| `--stream`          | Stream tokens instead of single output | false                    | ❌        |
| `-j, --json`        | Print full JSON response               | false                    | ❌        |

---

## 🗓️ Changelog

**v0.0.1 (2025-09-16)**  
- First public release 💥  
- Basic prompt + system messages  
- Hugging Face model selection  
- Streaming + JSON output  
- Windows & `.env` support

## 🎯 Why this repo exists

This repo initially was made so my friend **Egor (Voppor41)** can get a quick start with AI on Hugging Face.  
`qwen-cli` is a simple tool to try out prompts, models, and see how it all works — right from the terminal.
