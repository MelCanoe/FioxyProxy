# ===== Imports =====

from mitmproxy import http
import time

from storage.database import Database


# ===== Classes =====

class ProxyAddon:
    def __init__(self, db: Database, webApp) -> None:
        self.db = db
        self.webApp = webApp

    def request(self, flow: http.HTTPFlow) -> None:
        flow.metadata["start_time"] = time.time()
        print(f'[REQUEST] {flow.request.method} {flow.request.pretty_url}')

    def response(self, flow: http.HTTPFlow) -> None:
        duration = time.time() - flow.metadata.get("start_time", time.time())

        flowData = {
            "timestamp": flow.metadata["start_time"],
            "method": flow.request.method,
            "url": flow.request.pretty_url,
            "host": flow.request.host,
            "path": flow.request.path,
            "request_headers": dict(flow.request.headers),
            "request_body": flow.request.get_content(),
            "status_code": flow.response.status_code,
            "response_headers": dict(flow.response.headers),
            "response_body": flow.response.get_content(),
            "duration": round(duration, 3),
        }

        requestId = self.db.save_flow(flowData)
        print(
            f'[RESPONSE] {flow.response.status_code} {flow.request.pretty_url} : id #{requestId}'  # noqa
        )

        if self.webApp:
            savedData = self.db.get_by_id(requestId)
            self.webApp.emit_new_request(savedData)
