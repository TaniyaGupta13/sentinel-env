import uuid
from typing import Tuple, Dict, Any, List
from models import SentinelAction, SentinelObservation, SentinelState, CloudResource


class SentinelEnv:

    def __init__(self):
        self.resources: List[CloudResource] = []
        self.logs: List[str] = []
        self._state = SentinelState()

    def get_metadata(self) -> dict:
        return {
            "name": "sentinel_env",
            "description": "Cybersecurity Sentinel Environment for Cloud Security Tasks",
            "version": "1.0.0",
            "author": "Rudra Patel",
            "tasks": [
                {"id": "easy-lockdown", "difficulty": "easy"},
                {"id": "medium-access", "difficulty": "medium"},
                {"id": "hard-breach", "difficulty": "hard"},
            ],
        }

    def reset(self, task_id: str = "easy-lockdown") -> SentinelObservation:
        self.resources = []
        self.logs = []
        self._state = SentinelState(
            episode_id=str(uuid.uuid4()),
            step_count=0,
            current_task_id=task_id,
        )
        self.logs = [f"System initialized for task: {task_id}"]
        if task_id == "easy-lockdown":
            self.resources = [
                CloudResource(id="s3-vault", type="bucket", status="public", meta={"data": "PII"})
            ]
        elif task_id == "medium-access":
            self.resources = [
                CloudResource(id="user-dev-01", type="iam_user", status="admin_access")
            ]
        elif task_id == "hard-breach":
            self.resources = [
                CloudResource(id="web-server", type="firewall", status="port_22_open"),
                CloudResource(id="attacker-ip", type="log_entry", status="brute_force_detected"),
            ]
        return self._generate_observation(f"Environment Reset Successfully for task: {task_id}")

    def step(self, action: SentinelAction) -> Tuple[SentinelObservation, float, bool, Dict[str, Any]]:
        self._state.step_count += 1
        reward = 0.0
        done = False
        msg = "No change detected."
        task = self._state.current_task_id

        if task == "easy-lockdown":
            if action.command == "lockdown" and action.target_id == "s3-vault":
                self.resources[0].status = "private"
                reward = 1.0
                done = True
                msg = "SUCCESS: S3 Bucket is now private."
            else:
                reward = -0.1
                msg = "Wrong action. Try: command='lockdown', target_id='s3-vault'."

        elif task == "medium-access":
            if action.command == "revoke_admin" and action.target_id == "user-dev-01":
                self.resources[0].status = "read_only"
                reward = 1.0
                done = True
                msg = "SUCCESS: Admin rights revoked, user set to Read-Only."
            else:
                reward = -0.1
                msg = "Wrong action. Try: command='revoke_admin', target_id='user-dev-01'."

        elif task == "hard-breach":
            ip_blocked = any(
                r.id == "attacker-ip" and r.status == "blocked"
                for r in self.resources
            )
            if action.command == "block_ip" and action.target_id == "attacker-ip":
                for r in self.resources:
                    if r.id == "attacker-ip":
                        r.status = "blocked"
                reward = 0.5
                msg = "IP Blocked. Now close the open port."
            elif action.command == "close_port" and action.target_id == "web-server":
                if ip_blocked:
                    for r in self.resources:
                        if r.id == "web-server":
                            r.status = "port_22_closed"
                    reward = 1.0
                    done = True
                    msg = "SUCCESS: Attack stopped and port secured."
                else:
                    reward = -0.1
                    msg = "Port close failed. Block the attacker IP first."
            else:
                reward = -0.1
                msg = "Unknown action. Try block_ip on attacker-ip, then close_port on web-server."

        return self._generate_observation(msg), reward, done, {}

    def _generate_observation(self, message: str) -> SentinelObservation:
        return SentinelObservation(
            inventory=self.resources,
            security_logs=self.logs,
            terminal_output=message,
        )