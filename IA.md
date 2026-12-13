# IA.md - Projet 3

### Claude 13/12

Demande : Aide moi à faire une base de proxy super simple qui loggue simplement le trafic http/https avec **mitmproxy** en Python.

Dans main.py :

```python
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

```

Dans proxy/engine.py :

```python
# ===== Imports =====

from mitmproxy import http


# ===== Classes =====

class ProxyAddon:
    def request(self, flow: http.HTTPFlow) -> None:
        print(f'[REQUEST] {flow.request.method} {flow.request.pretty_url}')

    def response(self, flow: http.HTTPFlow) -> None:
        print(
            f'[RESPONSE] {flow.response.status_code} {flow.request.pretty_url}'
        )

```