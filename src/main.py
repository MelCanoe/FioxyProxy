# ===== Imports =====

import asyncio
import threading

from mitmproxy.options import Options
from mitmproxy.tools.dump import DumpMaster

from proxy.engine import ProxyAddon
from storage.database import Database
from web.app import WebApp


# ===== Functions =====


async def start_proxy(
        db, webApp=None,
        host: str = '127.0.0.1', port: int = 8080
) -> None:
    proxyOptions = Options(listen_host=host, listen_port=port)
    proxy = DumpMaster(proxyOptions)
    proxyAddons = ProxyAddon(db, webApp)

    proxy.addons.add(proxyAddons)
    webApp.set_proxy(proxyAddons)

    print(f'[+] Proxy started on {host}:{port}')
    await proxy.run()


# ===== Execution =====

if __name__ == '__main__':
    db = Database()
    print('[*] Database initialized.')
    webApp = WebApp(db, host='127.0.0.1', port=5000)

    webThread = threading.Thread(target=webApp.run, daemon=True)
    webThread.start()

    asyncio.run(start_proxy(db, webApp))
