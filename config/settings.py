import os

BOT_TOKEN = os.getenv("BOT_TOKEN", "8682757786:AAHikghKOysutRZmHy_l6o8ufAdnV9LPzQg")
ALLOWED_USER_ID = int(os.getenv("ALLOWED_USER_ID", "5421150079"))

HPC_HOST = os.getenv("HPC_HOST", "your.hpc.host")
HPC_PORT = int(os.getenv("HPC_PORT", "22"))
HPC_USER = os.getenv("HPC_USER", "your_hpc_username")
SSH_KEY_PATH = os.getenv("SSH_KEY_PATH", r"C:\Users\PhamTuanAnh\.ssh\id_ed25519")

VPN_GATEWAY = os.getenv("VPN_GATEWAY", "118.70.209.178") 


HPC_QUEUE_CMD = os.getenv("HPC_QUEUE_CMD", f"squeue -u {HPC_USER}")
HPC_SUBMIT_CMD = os.getenv("HPC_SUBMIT_CMD", "sbatch train.sh")

SOPHOS_CLI_PATH = os.getenv(
    "SOPHOS_CLI_PATH",
    r"C:\Program Files (x86)\Sophos\Connect\sccli.exe"
)

VPN_PROFILE_NAME = os.getenv("VPN_PROFILE_NAME", "HPC-VPN")
VPN_TEST_HOST = os.getenv("VPN_TEST_HOST", HPC_HOST)
VPN_TEST_PORT = int(os.getenv("VPN_TEST_PORT", "22")) 
GITHUB_USERNAME = os.getenv("GITHUB_USERNAME", "ta01012004")
GITHUB_BRANCH = os.getenv("GITHUB_BRANCH", "main")

# Repo local trên laptop, là nơi Codex sẽ sửa code
LOCAL_REPO_PATH = os.getenv("LOCAL_REPO_PATH", r"C:\Users\PhamTuanAnh\bridge_system")

# Repo trên HPC để git pull
HPC_REPO_PATH = os.getenv("HPC_REPO_PATH", "~/bridge_system")