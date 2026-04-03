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

Sentinel-Env is an OpenEnv-compliant environment designed to train and evaluate AI agents on real-world DevSecOps tasks. 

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