import asyncio

from agents.hpc_agent import HPCAgent
from agents.vpn_agent import VPNAgent


class CommandRouter:
    @staticmethod
    async def handle_ping() -> str:
        return "pong"

    @staticmethod
    async def handle_vpn_status() -> str:
        return await asyncio.to_thread(VPNAgent.get_status_text)

    @staticmethod
    async def handle_login() -> str:
        return await asyncio.to_thread(HPCAgent.test_login)

    @staticmethod
    async def handle_status() -> str:
        return await asyncio.to_thread(HPCAgent.get_status)

    @staticmethod
    async def handle_nodes() -> str:
        return await asyncio.to_thread(HPCAgent.get_idle_nodes)

    @staticmethod
    async def handle_train() -> str:
        return await asyncio.to_thread(HPCAgent.submit_train)

    @staticmethod
    async def handle_stop(job_id: str) -> str:
        return await asyncio.to_thread(HPCAgent.stop_job, job_id)