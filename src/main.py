# ===== Imports =====

from mitmproxy.options import Options
from mitmproxy.tools.dump import DumpMaster

from proxy.engine import ProxyAddon


# ===== Functions =====

async def start_proxy(host: str = '127.0.0.1', port: int = 8080) -> None:
    proxyOptions = Options(listen_host=host, listen_port=port)
    proxy = DumpMaster(proxyOptions)
    proxy.addons.add(ProxyAddon())

    print(f'[+] Proxy started on {host}:{port}')
    await proxy.run()


# ===== Execution =====

if __name__ == '__main__':
    import asyncio
    asyncio.run(start_proxy())
