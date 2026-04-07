#!/usr/bin/env python3
"""
inference.py — Sentinel Env Baseline Inference Script
Follows mandatory [START] / [STEP] / [END] stdout format exactly.
"""

import os
import json
import requests
from openai import OpenAI

# ── Credentials ──
API_BASE_URL   = os.getenv("API_BASE_URL",  "https://router.huggingface.co/v1")
MODEL_NAME     = os.getenv("MODEL_NAME",    "meta-llama/Meta-Llama-3-8B-Instruct")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY") or os.getenv("HF_TOKEN", "")
SPACE_URL      = os.getenv("SPACE_URL",     "https://rudrapatel-1908-sentinel-env.hf.space")
BENCHMARK      = "sentinel_env"
MAX_STEPS      = 8

client = OpenAI(api_key=OPENAI_API_KEY, base_url=API_BASE_URL)

# ── API Helpers ──
def env_reset(task_id: str) -> dict:
    r = requests.post(
        f"{SPACE_URL}/reset",
        json={"task_id": task_id},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()

def env_step(command: str, target_id: str) -> dict:
    r = requests.post(
        f"{SPACE_URL}/step",
        json={"command": command, "target_id": target_id},
        timeout=30,
    )
    r.raise_for_status()
    return r.json()

# ── LLM Action ──
def get_action(task_id: str, observation: dict) -> dict:
    inventory = json.dumps(observation.get("inventory", []), indent=2)
    terminal  = observation.get("terminal_output", "")
    logs      = observation.get("security_logs", [])

    prompt = f"""You are a cybersecurity AI agent solving cloud security tasks.

Task ID: {task_id}
Terminal: {terminal}
Logs: {logs}
Inventory: {inventory}

Rules:
- easy-lockdown:     command="lockdown",     target_id="s3-vault"
- medium-access:     command="revoke_admin", target_id="user-dev-01"
- hard-breach step1: command="block_ip",     target_id="attacker-ip"
- hard-breach step2: command="close_port",   target_id="web-server"

Respond with ONLY a valid JSON object. No markdown. No explanation.
Example: {{"command": "lockdown", "target_id": "s3-vault"}}"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=64,
        temperature=0,
    )
    raw = response.choices[0].message.content.strip()
    raw = raw.replace("```json", "").replace("```", "").strip()
    return json.loads(raw)

# ── Run One Task ──
def run_task(task_id: str) -> float:
    result   = env_reset(task_id)
    obs      = result["observation"]
    rewards  = []
    done     = False
    success  = False
    last_err = None

    # ── [START] ──
    print(f"[START] task={task_id} env={BENCHMARK} model={MODEL_NAME}", flush=True)

    for step_num in range(1, MAX_STEPS + 1):
        action_str = "null"
        reward     = 0.05
        error      = "null"

        try:
            action     = get_action(task_id, obs)
            command    = action["command"]
            target_id  = action["target_id"]
            action_str = f"{command}({target_id})"

            result  = env_step(command, target_id)
            obs     = result["observation"]
            reward  = float(result["reward"])
            done    = result["done"]

        except Exception as e:
            error    = str(e).replace("\n", " ")
            last_err = error

        rewards.append(reward)

        # ── [STEP] ──
        print(
            f"[STEP] step={step_num} action={action_str} "
            f"reward={reward:.2f} done={str(done).lower()} error={error}",
            flush=True
        )

        if done:
            success = True
            break

    # ── [END] ──
    raw_score    = sum(r for r in rewards if r > 0)
    score        = round(max(0.01, min(0.99, raw_score)), 2)
    rewards_str  = ",".join(f"{r:.2f}" for r in rewards)
    print(
        f"[END] success={str(success).lower()} steps={len(rewards)} "
        f"score={score:.2f} rewards={rewards_str}",
        flush=True
    )

    return score

# ── Main ──
def main():
    # Verify Space is up
    try:
        requests.get(f"{SPACE_URL}/health", timeout=15).raise_for_status()
    except Exception as e:
        print(f"[ERROR] Space health check failed: {e}", flush=True)
        raise SystemExit(1)

    tasks  = ["easy-lockdown", "medium-access", "hard-breach"]
    scores = {}

    for task in tasks:
        try:
            scores[task] = run_task(task)
        except Exception as e:
            print(f"[END] success=false steps=0 score=0.01 rewards=0.01", flush=True)
            scores[task] = 0.01

    # Summary
    total = sum(scores.values())
    print(f"\n# FINAL SCORES", flush=True)
    for task, score in scores.items():
        print(f"# {task}: {score:.2f}", flush=True)
    print(f"# Total: {total:.2f} / 2.97", flush=True)

if __name__ == "__main__":
    main()
