# ===== Imports =====

from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO
import threading

from repeater.engine import Repeater
from fuzzer.engine import Fuzzer


# ===== Classes =====

class WebApp:
    def __init__(self, db, host: str, port: int):
        self.db = db
        self.repeater = Repeater()
        self.fuzzer = Fuzzer()
        self.proxy = None
        self.host = host
        self.port = port
        self.app = Flask(__name__)
        self.socketio = SocketIO(self.app, cors_allowed_origins="*")
        self._register_routes()

    def _register_routes(self):
        @self.app.route("/")
        def index():
            return render_template('index.html')

        @self.app.route("/api/requests")
        def get_requests():
            rows = self.db.get_all()
            return jsonify(rows)

        @self.app.route("/api/requests/<int:request_id>")
        def get_request_detail(request_id):
            row = self.db.get_by_id(request_id)
            if row is None:
                return jsonify({"error": "Not found"}), 404
            return jsonify(row)

        @self.app.route("/api/repeater", methods=["POST"])
        def repeater_send():
            data = request.get_json()
            result = self.repeater.send(
                method=data.get("method", "GET"),
                url=data["url"],
                headers=data.get("headers"),
                body=data.get("body")
            )
            return jsonify(result)

        @self.app.route("/api/fuzzer/start", methods=["POST"])
        def fuzzer_start():
            data = request.get_json()
            method = data.get("method", "GET")
            url = data["url"]
            headers = data.get("headers")
            body = data.get("body")
            payloads = data.get("payloads", [])

            def on_result(result):
                self.socketio.emit("fuzzer_result", result)

            fuzzerThread = threading.Thread(target=self.fuzzer.run, kwargs={
                "method": method,
                "url": url,
                "headers": headers,
                "body": body,
                "payloads": payloads,
                "callback": on_result
            }, daemon=True)
            fuzzerThread.start()
            return jsonify({"status": "started", "total": len(payloads)})

        @self.app.route("/api/fuzzer/stop", methods=["POST"])
        def fuzzer_stop():
            self.fuzzer.stop()
            return jsonify({"status": "stopped"})

        @self.app.route("/api/intercept/toggle", methods=["POST"])
        def intercept_toggle():
            self.proxy.toggle_interception()
            if self.proxy.intercept_enabled:
                return jsonify({"status": "enabled"})
            else:
                return jsonify({"status": "disabled"})

        @self.app.route("/api/intercept/forward", methods=["POST"])
        def forward_flow():
            data = request.get_json()
            flowId = data["flow_id"]
            modifications = data.get("modifications")
            success = self.proxy.forward_flow(flowId, modifications)
            if success:
                return jsonify({"status": "forwarded"})
            return jsonify({"status": "failed"})

        @self.app.route("/api/intercept/drop", methods=["POST"])
        def drop_flow():
            data = request.get_json()
            flowId = data["flow_id"]
            success = self.proxy.drop_flow(flowId)
            if success:
                return jsonify({"status": "dropped"})
            return jsonify({"status": "failed"})

        @self.app.route("/api/requests/clear", methods=["POST"])
        def clear_requests():
            self.db.clear_all()
            return jsonify({"status": "cleared"})

    def emit_new_request(self, data):
        self.socketio.emit('new_request', data)

    def emit_intercept(self, flowId, flow):
        data = {
            "flow_id": flowId,
            "method": flow.request.method,
            "url": flow.request.pretty_url,
            "headers": dict(flow.request.headers),
            "body": flow.request.get_content().decode(
                'utf-8', errors="replace"
            )
        }
        self.socketio.emit("intercepted_request", data)

    def set_proxy(self, proxyAddon):
        self.proxy = proxyAddon

    def run(self):
        print(f'[*] Web interface started on {self.host}:{self.port}')
        self.socketio.run(
            self.app,
            host=self.host, port=self.port,
            allow_unsafe_werkzeug=True
        )
