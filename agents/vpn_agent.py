import os
import socket
import subprocess
import time

from config.settings import (
    SOPHOS_CLI_PATH,
    VPN_PROFILE_NAME,
    VPN_TEST_HOST,
    VPN_TEST_PORT,
)


class VPNAgent:
    @staticmethod
    def cli_exists() -> bool:
        return os.path.exists(SOPHOS_CLI_PATH)

    @staticmethod
    def can_reach_hpc(timeout: int = 3) -> bool:
        try:
            with socket.create_connection((VPN_TEST_HOST, VPN_TEST_PORT), timeout=timeout):
                return True
        except Exception:
            return False

    @staticmethod
    def get_status_text() -> str:
        if not VPNAgent.cli_exists():
            return f"Không tìm thấy Sophos CLI tại: {SOPHOS_CLI_PATH}"

        try:
            result = subprocess.run(
                [SOPHOS_CLI_PATH, "status"],
                capture_output=True,
                text=True,
                timeout=15,
                shell=False
            )
            output = (result.stdout or "") + (result.stderr or "")
            return output.strip() if output.strip() else "Không lấy được trạng thái Sophos."
        except Exception as e:
            return f"Lỗi khi kiểm tra trạng thái VPN: {e}"

    @staticmethod
    def connect() -> str:
        if not VPNAgent.cli_exists():
            return f"Không tìm thấy Sophos CLI tại: {SOPHOS_CLI_PATH}"

        try:
            result = subprocess.run(
                [SOPHOS_CLI_PATH, "connect", "-n", VPN_PROFILE_NAME],
                capture_output=True,
                text=True,
                timeout=30,
                shell=False
            )
            output = (result.stdout or "") + (result.stderr or "")
            return output.strip() if output.strip() else "Đã gửi lệnh connect tới Sophos."
        except Exception as e:
            return f"Lỗi khi bật Sophos VPN: {e}"

    @staticmethod
    def ensure_connected(wait_seconds: int = 12) -> tuple[bool, str]:
        if VPNAgent.can_reach_hpc():
            return True, "VPN đã sẵn sàng."

        connect_msg = VPNAgent.connect()

        for _ in range(wait_seconds):
            if VPNAgent.can_reach_hpc():
                return True, f"VPN đã kết nối.\n{connect_msg}"
            time.sleep(1)

        status_text = VPNAgent.get_status_text()
        return False, f"Không kết nối được VPN/HPC.\n{connect_msg}\n\nSophos status:\n{status_text}"