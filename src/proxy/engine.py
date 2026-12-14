# ===== Imports =====

from mitmproxy import http
import time

from storage.database import Database


# ===== Classes =====

class ProxyAddon:
    def __init__(self, db: Database, webApp) -> None:
        self.db = db
        self.webApp = webApp
        self.intercept_enabled = False
        self.intercepted_flows = {}

    def request(self, flow: http.HTTPFlow) -> None:
        flow.metadata["start_time"] = time.time()
        print(f'[REQUEST] {flow.request.method} {flow.request.pretty_url}')

        if self.intercept_enabled:
            flow.intercept()
            flowId = id(flow)
            self.intercepted_flows[flowId] = flow
            print(f'[!] Flow intercepted. Id #{flowId}')

            if self.webApp:
                self.webApp.emit_intercept(flowId, flow)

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

    def forward_flow(self, flowId, modification=None):
        flow = self.intercepted_flows.pop(flowId, None)
        if not flow:
            return False

        if modification:
            if "method" in modification:
                flow.request.method = modification["method"]
            if "url" in modification:
                flow.request.url = modification["url"]
            if "headers" in modification:
                flow.request.headers.clear()
                for key, value in modification["headers"].items():
                    flow.request.headers[key] = value
            if "body" in modification:
                flow.request.set_content(modification["body"].encode())

        flow.resume()
        print(f'[!] Flow forwarded | Id #{flowId}')
        return True

    def drop_flow(self, flowId):
        flow = self.intercepted_flows.pop(flowId, None)
        if not flow:
            return False

        flow.kill()
        print(f'[!] Flow dropped | Id #{flowId}')
        return True

    def toggle_interception(self):
        if self.intercept_enabled:
            self.intercept_enabled = False
        else:
            self.intercept_enabled = True

        if not self.intercept_enabled:
            for flowId in list(self.intercepted_flows.keys()):
                self.forward_flow(flowId)
