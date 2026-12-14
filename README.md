# Fioxy Proxy

Proxy HTTP/HTTPS d'interception et d'analyse de trafic web, inspiré de Burp Suite. Développé en Python avec une interface web.

## Fonctionnalités

- **History** — Log de toutes les requêtes/réponses passant par le proxy, avec filtre et détail
- **Intercept** — Interception en temps réel des requêtes, modification et forward/drop avant envoi au serveur
- **Repeater** — Rejeu et modification manuelle de requêtes HTTP
- **Fuzzer** — Injection de payloads en masse sur des positions définies dans la requête

## Stack

- **Proxy** : mitmproxy
- **Backend** : Flask + Flask-SocketIO
- **Frontend** : HTML/CSS/JS + WebSocket
- **Base de données** : SQLite

## Installation

```bash
git clone https://github.com/MelCanoe/fioxy-proxy.git
cd fioxy-proxy
python -m venv .venv
.venv\Scripts\activate
pip install mitmproxy flask flask-socketio httpx
```

## Utilisation

```bash
cd src
python main.py
```

- Interface web : `http://127.0.0.1:5000`
- Proxy : `127.0.0.1:8080`

Configurer le navigateur pour utiliser le proxy sur `127.0.0.1:8080`. Pour le HTTPS, installer le certificat CA de mitmproxy (`~/.mitmproxy/mitmproxy-ca-cert.pem`) dans le navigateur.

## Structure

```
src/
├── main.py
├── proxy/
│   └── engine.py
├── storage/
│   └── database.py
├── web/
│   ├── app.py
│   ├── templates/
│   │   └── index.html
│   └── static/
│       ├── css/style.css
│       └── js/app.js
├── repeater/
│   └── engine.py
└── fuzzer/
    └── engine.py
```
