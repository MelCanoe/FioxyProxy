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
