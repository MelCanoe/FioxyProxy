# ===== Imports =====

from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO

from repeater.engine import Repeater


# ===== Classes =====

class WebApp:
    def __init__(self, db, host: str, port: int):
        self.db = db
        self.repeater = Repeater()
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

    def emit_new_request(self, data):
        self.socketio.emit('new_request', data)

    def run(self):
        print(f'[*] Web interface started on {self.host}:{self.port}')
        self.socketio.run(
            self.app,
            host=self.host, port=self.port,
            allow_unsafe_werkzeug=True
        )
