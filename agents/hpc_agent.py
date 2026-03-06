import paramiko

from config.settings import (
    HPC_HOST,
    HPC_PORT,
    HPC_USER,
    SSH_KEY_PATH,
    HPC_QUEUE_CMD,
    HPC_SUBMIT_CMD,
)
from agents.vpn_agent import VPNAgent


class HPCAgent:
    @staticmethod
    def run_ssh_command(command: str, timeout: int = 30) -> str:
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        try:
            client.connect(
                hostname=HPC_HOST,
                port=HPC_PORT,
                username=HPC_USER,
                key_filename=SSH_KEY_PATH,
                timeout=timeout,
            )

            stdin, stdout, stderr = client.exec_command(command, timeout=timeout)
            out = stdout.read().decode("utf-8", errors="ignore").strip()
            err = stderr.read().decode("utf-8", errors="ignore").strip()

            if out and err:
                return f"STDOUT:\n{out}\n\nSTDERR:\n{err}"
            if err:
                return f"STDERR:\n{err}"
            return out if out else "Lệnh chạy xong nhưng không có output."
        finally:
            client.close()

    @classmethod
    def test_login(cls) -> str:
        ok, msg = VPNAgent.ensure_connected()
        if not ok:
            return msg

        return cls.run_ssh_command("hostname && whoami && date")

    @classmethod
    def get_status(cls) -> str:
        ok, msg = VPNAgent.ensure_connected()
        if not ok:
            return msg

        return cls.run_ssh_command(HPC_QUEUE_CMD)

    @classmethod
    def get_idle_nodes(cls) -> str:
        ok, msg = VPNAgent.ensure_connected()
        if not ok:
            return msg

        # Liệt kê các node đang idle
        cmd = r'''bash -lc "sinfo -N -h -o '%N %t %C %m %G' | grep idle"'''
        return cls.run_ssh_command(cmd)

    @classmethod
    def submit_train(cls) -> str:
        ok, msg = VPNAgent.ensure_connected()
        if not ok:
            return msg

        # Kiểm tra nhanh node idle trước khi submit
        idle_cmd = r'''bash -lc "sinfo -N -h -o '%N %t %C %m %G' | grep idle | head -n 5"'''
        idle_info = cls.run_ssh_command(idle_cmd)

        submit_result = cls.run_ssh_command(HPC_SUBMIT_CMD)

        return (
            "Đã kiểm tra node rảnh trước khi submit.\n\n"
            f"Idle nodes (tối đa 5):\n{idle_info}\n\n"
            f"Kết quả submit:\n{submit_result}"
        )

    @classmethod
    def stop_job(cls, job_id: str) -> str:
        ok, msg = VPNAgent.ensure_connected()
        if not ok:
            return msg

        command = f"scancel {job_id}"
        return cls.run_ssh_command(command)