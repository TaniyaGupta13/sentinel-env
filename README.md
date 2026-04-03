---
title: Sentinel Env
emoji: 🛡️
colorFrom: blue
colorTo: red
sdk: docker
app_port: 7860
pinned: false
---

# Sentinel-Env: Cloud Security Remediation Sandbox 🛡️
*A Secure Cybersecurity Playground for OpenEnv AI Agents*
Sentinel-Env is an OpenEnv-compliant environment designed to train and evaluate AI agents on real-world DevSecOps tasks. It provides a sandboxed "world" where agents must identify security misconfigurations and execute remediation actions to secure cloud infrastructure.

## 🛠️ Task Difficulty & Grading
| Task ID | Difficulty | Objective | Grader Logic |
| :--- | :--- | :--- | :--- |
| **easy-lockdown** | Easy | Secure a public S3 bucket | 1.0 if status becomes 'private' |
| **medium-access** | Medium | Revoke Admin rights | 1.0 if role is 'read_only' |
| **hard-breach** | Hard | Incident Response | 0.5 for IP block, 1.0 for port closure |

## 🚀 How to Use
1. **Reset:** POST to `/reset` with `task_id`.
2. **Step:** POST to `/step` with your `SentinelAction`.
3. **State:** GET `/state` to see the full internal cloud status.

## 🚀 Project Demo
*An AI agent (Llama 3) identifying a public S3 bucket and successfully executing a 'lockdown' command.*

## 💡 Inspiration & Problem Statement
In the rapidly evolving landscape of cloud computing, human error remains the leading cause of data breaches. Manual security audits are slow and prone to oversight.
**The Problem:** There are very few standardized, "gym-like" environments where AI agents can safely practice security remediation without touching production code.
**The Solution:** We built Sentinel-Env to bridge this gap. By providing a structured environment with clear rewards, we enable developers to build and test autonomous security agents that can respond to threats at machine speed.

## ✨ Key Features
**Multi-Step Security Tasks:** Challenges range from simple S3 bucket lockdowns to complex multi-vector breach mitigation.
**Real-Time Terminal Feedback:** The environment provides detailed "Terminal" output, allowing agents to learn from mistakes and correct their actions.
**OpenEnv Native:** Fully compliant with the OpenEnv specification, including mandatory /reset, /step, and /metadata API endpoints.
**Llama 3 Integration:** Optimized for Meta’s Llama 3 8B Instruct model, proving that lightweight open-source models can solve sophisticated DevSecOps problems.

## 🛠️ How It Works
*Sentinel-Env operates as a State-Machine.*
**Observation:** The agent receives a snapshot of the current cloud state (e.g., "Port 80 is open on the web-server").
**Reasoning:** Using a Large Language Model (LLM), the agent decides on a security-focused action.
**Action:** The agent sends a command (e.g., close_port) to the Sentinel-Env API.
**Reward:** The environment evaluates the action and returns a reward ($0.0$ to $1.0$) based on whether the security posture improved.

## ⚙️ Tech Stack
**Core Framework:** openenv-core, FastAPI
**AI / Inference:** Meta Llama 3 8B Instruct (via Hugging Face Router)
**Deployment:** Docker, Hugging Face Spaces
**Language:** Python 3.10+
**Standard:** OpenAI-compatible API spec

## 💠 Pre-Requisites
1. git should be downloaded before hand.
2. python version 3.13.7 should be downloaded before hand.

## 💻 Installation & Usage
1. **Clone the Repository**
Bash
git clone https://github.com/TaniyaGupta13/sentinel-env.git
cd sentinel-env
2. **Install Dependencies**
Bash
pip install -r requirements.txt
pip install "openenv-core[core]>=0.2.1"
3. **Set Environment Variables**
Create a .env file and enter your Hugging Face credentials:
Bash
$env:HF_TOKEN="your_huggingface_token"
$env:API_BASE_URL="https://router.huggingface.co/v1"
$env:MODEL_NAME="meta-llama/Meta-Llama-3-8B-Instruct"
5. **Run the Inference Baseline**
Ensure your HF_TOKEN is set in your environment variables, then run:
Bash
python inference.py

## 🚧 Challenges & What's Next
**Challenges**
Environment Compliance: Ensuring the pyproject.toml met the strict "Multi-Mode" requirements for the OpenEnv validator.
Feedback Loops: Designing rewards that guide an agent through a multi-step breach without giving away the answer too easily.
**What's Next?**
RL Training: Moving from a simple inference baseline to a full Reinforcement Learning (PPO/GRPO) pipeline.
Dynamic Scenarios: Generating random security "chaos" events to test agent resilience in unpredictable environments.
Expanded Resource Library: Adding support for IAM role misconfigurations and Kubernetes pod security policies.
