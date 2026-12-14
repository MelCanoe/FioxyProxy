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

### Claude 14/12

Demande : Fais moi la template du index.html pour mon Proxy en te basant sur mon code. HTML CSS et JS

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>PyProxy - HTTP Interceptor</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body>
    <header>
        <div class="logo">
            <span class="logo-icon">&#9775;</span>
            <h1>PyProxy</h1>
        </div>
        <nav>
            <button class="nav-btn active" data-tab="history">History</button>
            <button class="nav-btn" data-tab="intercept">Intercept</button>
            <button class="nav-btn" data-tab="repeater">Repeater</button>
            <button class="nav-btn" data-tab="fuzzer">Fuzzer</button>
        </nav>
        <div class="status">
            <span class="status-dot" id="statusDot"></span>
            <span id="statusText">Connected</span>
        </div>
    </header>

    <main>
        <!-- History Tab -->
        <section class="tab-content active" id="tab-history">
            <div class="toolbar">
                <input type="text" id="filterInput" placeholder="Filter by URL, method, status..." />
                <button id="clearBtn" class="btn btn-danger">Clear History</button>
            </div>

            <div class="split-panel">
                <div class="request-list-panel">
                    <table id="requestTable">
                        <thead>
                            <tr>
                                <th>#</th>
                                <th>Method</th>
                                <th>Host</th>
                                <th>Path</th>
                                <th>Status</th>
                                <th>Duration</th>
                            </tr>
                        </thead>
                        <tbody id="requestTableBody">
                        </tbody>
                    </table>
                </div>

                <div class="detail-panel" id="detailPanel">
                    <div class="detail-placeholder">
                        <p>Select a request to view details</p>
                    </div>
                    <div class="detail-content" id="detailContent" style="display: none;">
                        <div class="detail-tabs">
                            <button class="detail-tab active" data-detail="request">Request</button>
                            <button class="detail-tab" data-detail="response">Response</button>
                        </div>

                        <div class="detail-section active" id="detail-request">
                            <div class="detail-url" id="detailUrl"></div>
                            <h3>Headers</h3>
                            <pre id="requestHeaders" class="headers-block"></pre>
                            <h3>Body</h3>
                            <pre id="requestBody" class="body-block"></pre>
                        </div>

                        <div class="detail-section" id="detail-response">
                            <div class="detail-status" id="detailStatus"></div>
                            <h3>Headers</h3>
                            <pre id="responseHeaders" class="headers-block"></pre>
                            <h3>Body</h3>
                            <pre id="responseBody" class="body-block"></pre>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Intercept Tab (placeholder) -->
        <section class="tab-content" id="tab-intercept">
            <div class="placeholder-tab">
                <p>Intercept module - Coming soon</p>
            </div>
        </section>

        <!-- Repeater Tab (placeholder) -->
        <section class="tab-content" id="tab-repeater">
            <div class="placeholder-tab">
                <p>Repeater module - Coming soon</p>
            </div>
        </section>

        <!-- Fuzzer Tab (placeholder) -->
        <section class="tab-content" id="tab-fuzzer">
            <div class="placeholder-tab">
                <p>Fuzzer module - Coming soon</p>
            </div>
        </section>
    </main>

    <script src="https://cdnjs.cloudflare.com/ajax/libs/socket.io/4.7.4/socket.io.min.js"></script>
    <script src="{{ url_for('static', filename='js/app.js') }}"></script>
</body>
</html>
```

```css
/* ===== Reset & Base ===== */

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
    background-color: #0a0a0f;
    color: #c8c8d0;
    height: 100vh;
    display: flex;
    flex-direction: column;
    overflow: hidden;
}

/* ===== Header ===== */

header {
    display: flex;
    align-items: center;
    padding: 0 20px;
    height: 50px;
    background-color: #12121a;
    border-bottom: 1px solid #2a2a3a;
    gap: 30px;
    flex-shrink: 0;
}

.logo {
    display: flex;
    align-items: center;
    gap: 10px;
}

.logo-icon {
    font-size: 22px;
    color: #7c6ff7;
}

.logo h1 {
    font-size: 16px;
    font-weight: 600;
    color: #e0e0e8;
    letter-spacing: 1px;
}

nav {
    display: flex;
    gap: 4px;
}

.nav-btn {
    background: none;
    border: none;
    color: #6a6a7a;
    font-family: inherit;
    font-size: 13px;
    padding: 8px 16px;
    cursor: pointer;
    border-radius: 6px;
    transition: all 0.2s;
}

.nav-btn:hover {
    color: #c8c8d0;
    background-color: #1a1a28;
}

.nav-btn.active {
    color: #7c6ff7;
    background-color: #1a1a28;
}

.status {
    margin-left: auto;
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 12px;
    color: #6a6a7a;
}

.status-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background-color: #4ade80;
}

.status-dot.disconnected {
    background-color: #ef4444;
}

/* ===== Main ===== */

main {
    flex: 1;
    overflow: hidden;
}

.tab-content {
    display: none;
    height: 100%;
}

.tab-content.active {
    display: flex;
    flex-direction: column;
}

/* ===== Toolbar ===== */

.toolbar {
    display: flex;
    padding: 10px 20px;
    gap: 10px;
    background-color: #0e0e16;
    border-bottom: 1px solid #2a2a3a;
    flex-shrink: 0;
}

#filterInput {
    flex: 1;
    background-color: #16161f;
    border: 1px solid #2a2a3a;
    color: #c8c8d0;
    font-family: inherit;
    font-size: 13px;
    padding: 8px 14px;
    border-radius: 6px;
    outline: none;
    transition: border-color 0.2s;
}

#filterInput:focus {
    border-color: #7c6ff7;
}

#filterInput::placeholder {
    color: #4a4a5a;
}

.btn {
    padding: 8px 16px;
    border: none;
    border-radius: 6px;
    font-family: inherit;
    font-size: 12px;
    cursor: pointer;
    transition: all 0.2s;
}

.btn-danger {
    background-color: #2a1a1a;
    color: #ef4444;
    border: 1px solid #3a2020;
}

.btn-danger:hover {
    background-color: #3a2020;
}

.btn-primary {
    background-color: #1a1a3a;
    color: #7c6ff7;
    border: 1px solid #2a2a4a;
}

.btn-primary:hover {
    background-color: #2a2a4a;
}

/* ===== Split Panel ===== */

.split-panel {
    display: flex;
    flex: 1;
    overflow: hidden;
}

.request-list-panel {
    flex: 1;
    overflow-y: auto;
    border-right: 1px solid #2a2a3a;
}

.detail-panel {
    width: 45%;
    min-width: 400px;
    overflow-y: auto;
    background-color: #0c0c14;
}

/* ===== Request Table ===== */

#requestTable {
    width: 100%;
    border-collapse: collapse;
    font-size: 12px;
}

#requestTable thead {
    position: sticky;
    top: 0;
    z-index: 10;
}

#requestTable th {
    background-color: #14141e;
    color: #8888a0;
    font-weight: 600;
    text-align: left;
    padding: 10px 14px;
    border-bottom: 1px solid #2a2a3a;
    text-transform: uppercase;
    font-size: 11px;
    letter-spacing: 0.5px;
}

#requestTable td {
    padding: 8px 14px;
    border-bottom: 1px solid #1a1a28;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    max-width: 300px;
}

#requestTable tbody tr {
    cursor: pointer;
    transition: background-color 0.1s;
}

#requestTable tbody tr:hover {
    background-color: #16161f;
}

#requestTable tbody tr.selected {
    background-color: #1a1a30;
}

/* ===== Method badges ===== */

.method {
    font-weight: 700;
    font-size: 11px;
    padding: 2px 8px;
    border-radius: 3px;
    display: inline-block;
    min-width: 50px;
    text-align: center;
}

.method-GET { color: #4ade80; background-color: #0a2a1a; }
.method-POST { color: #60a5fa; background-color: #0a1a2a; }
.method-PUT { color: #fbbf24; background-color: #2a2a0a; }
.method-DELETE { color: #ef4444; background-color: #2a0a0a; }
.method-PATCH { color: #c084fc; background-color: #1a0a2a; }
.method-OPTIONS { color: #6a6a7a; background-color: #1a1a1a; }
.method-HEAD { color: #6a6a7a; background-color: #1a1a1a; }

/* ===== Status badges ===== */

.status-code {
    font-weight: 600;
    font-size: 12px;
}

.status-2xx { color: #4ade80; }
.status-3xx { color: #60a5fa; }
.status-4xx { color: #fbbf24; }
.status-5xx { color: #ef4444; }

/* ===== Detail Panel ===== */

.detail-placeholder {
    display: flex;
    align-items: center;
    justify-content: center;
    height: 100%;
    color: #4a4a5a;
    font-size: 14px;
}

.detail-content {
    padding: 0;
}

.detail-tabs {
    display: flex;
    border-bottom: 1px solid #2a2a3a;
    background-color: #10101a;
    position: sticky;
    top: 0;
    z-index: 5;
}

.detail-tab {
    background: none;
    border: none;
    color: #6a6a7a;
    font-family: inherit;
    font-size: 12px;
    padding: 10px 20px;
    cursor: pointer;
    border-bottom: 2px solid transparent;
    transition: all 0.2s;
}

.detail-tab:hover {
    color: #c8c8d0;
}

.detail-tab.active {
    color: #7c6ff7;
    border-bottom-color: #7c6ff7;
}

.detail-section {
    display: none;
    padding: 16px 20px;
}

.detail-section.active {
    display: block;
}

.detail-url {
    font-size: 13px;
    color: #7c6ff7;
    padding: 10px 14px;
    background-color: #14141e;
    border-radius: 6px;
    margin-bottom: 16px;
    word-break: break-all;
}

.detail-status {
    font-size: 13px;
    padding: 10px 14px;
    background-color: #14141e;
    border-radius: 6px;
    margin-bottom: 16px;
}

.detail-section h3 {
    font-size: 11px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: #6a6a7a;
    margin-bottom: 8px;
    margin-top: 16px;
}

.detail-section h3:first-of-type {
    margin-top: 0;
}

.headers-block,
.body-block {
    background-color: #14141e;
    border: 1px solid #2a2a3a;
    border-radius: 6px;
    padding: 12px 14px;
    font-size: 12px;
    line-height: 1.6;
    overflow-x: auto;
    white-space: pre-wrap;
    word-break: break-all;
    color: #a0a0b0;
    max-height: 300px;
    overflow-y: auto;
}

/* ===== Placeholder Tab ===== */

.placeholder-tab {
    display: flex;
    align-items: center;
    justify-content: center;
    height: 100%;
    color: #4a4a5a;
    font-size: 16px;
}

/* ===== Scrollbar ===== */

::-webkit-scrollbar {
    width: 6px;
    height: 6px;
}

::-webkit-scrollbar-track {
    background: #0a0a0f;
}

::-webkit-scrollbar-thumb {
    background: #2a2a3a;
    border-radius: 3px;
}

::-webkit-scrollbar-thumb:hover {
    background: #3a3a4a;
}

/* ===== Duration ===== */

.duration {
    color: #6a6a7a;
    font-size: 11px;
}

.duration-slow {
    color: #fbbf24;
}

.duration-very-slow {
    color: #ef4444;
}
```

```js
// ===== State =====

let allRequests = [];
let selectedRequestId = null;


// ===== DOM Elements =====

const requestTableBody = document.getElementById('requestTableBody');
const filterInput = document.getElementById('filterInput');
const clearBtn = document.getElementById('clearBtn');
const detailPanel = document.getElementById('detailPanel');
const detailContent = document.getElementById('detailContent');
const statusDot = document.getElementById('statusDot');
const statusText = document.getElementById('statusText');


// ===== Tab Navigation =====

document.querySelectorAll('.nav-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));

        btn.classList.add('active');
        document.getElementById(`tab-${btn.dataset.tab}`).classList.add('active');
    });
});


// ===== Detail Tabs =====

document.querySelectorAll('.detail-tab').forEach(tab => {
    tab.addEventListener('click', () => {
        document.querySelectorAll('.detail-tab').forEach(t => t.classList.remove('active'));
        document.querySelectorAll('.detail-section').forEach(s => s.classList.remove('active'));

        tab.classList.add('active');
        document.getElementById(`detail-${tab.dataset.detail}`).classList.add('active');
    });
});


// ===== Formatting =====

function getMethodClass(method) {
    return `method method-${method}`;
}

function getStatusClass(statusCode) {
    if (statusCode >= 200 && statusCode < 300) return 'status-code status-2xx';
    if (statusCode >= 300 && statusCode < 400) return 'status-code status-3xx';
    if (statusCode >= 400 && statusCode < 500) return 'status-code status-4xx';
    if (statusCode >= 500) return 'status-code status-5xx';
    return 'status-code';
}

function getDurationClass(duration) {
    if (duration > 2) return 'duration duration-very-slow';
    if (duration > 0.5) return 'duration duration-slow';
    return 'duration';
}

function formatDuration(duration) {
    if (duration === null || duration === undefined) return '-';
    if (duration < 1) return `${Math.round(duration * 1000)}ms`;
    return `${duration.toFixed(2)}s`;
}

function formatHeaders(headersJson) {
    try {
        const headers = JSON.parse(headersJson);
        return Object.entries(headers)
            .map(([key, value]) => `${key}: ${value}`)
            .join('\n');
    } catch {
        return headersJson || '(empty)';
    }
}

function formatBody(body) {
    if (!body) return '(empty)';

    // Try to parse and pretty-print JSON
    try {
        const parsed = JSON.parse(body);
        return JSON.stringify(parsed, null, 2);
    } catch {
        return body;
    }
}


// ===== Render Table =====

function renderTable(requests) {
    const filter = filterInput.value.toLowerCase();

    const filtered = requests.filter(req => {
        if (!filter) return true;
        return (
            req.method.toLowerCase().includes(filter) ||
            req.url.toLowerCase().includes(filter) ||
            req.host.toLowerCase().includes(filter) ||
            String(req.status_code).includes(filter)
        );
    });

    requestTableBody.innerHTML = filtered.map(req => `
        <tr data-id="${req.id}" class="${req.id === selectedRequestId ? 'selected' : ''}"
            onclick="selectRequest(${req.id})">
            <td>${req.id}</td>
            <td><span class="${getMethodClass(req.method)}">${req.method}</span></td>
            <td>${escapeHtml(req.host)}</td>
            <td title="${escapeHtml(req.path)}">${escapeHtml(truncate(req.path, 60))}</td>
            <td><span class="${getStatusClass(req.status_code)}">${req.status_code || '-'}</span></td>
            <td><span class="${getDurationClass(req.duration)}">${formatDuration(req.duration)}</span></td>
        </tr>
    `).join('');
}

function truncate(str, maxLength) {
    if (!str) return '';
    return str.length > maxLength ? str.substring(0, maxLength) + '...' : str;
}

function escapeHtml(str) {
    if (!str) return '';
    const div = document.createElement('div');
    div.textContent = str;
    return div.innerHTML;
}


// ===== Select Request =====

async function selectRequest(requestId) {
    selectedRequestId = requestId;

    // Highlight selected row
    document.querySelectorAll('#requestTableBody tr').forEach(tr => {
        tr.classList.toggle('selected', Number(tr.dataset.id) === requestId);
    });

    // Fetch detail
    try {
        const response = await fetch(`/api/requests/${requestId}`);
        const data = await response.json();
        showDetail(data);
    } catch (err) {
        console.error('Error fetching request detail:', err);
    }
}

function showDetail(data) {
    document.querySelector('.detail-placeholder').style.display = 'none';
    detailContent.style.display = 'block';

    // Request tab
    document.getElementById('detailUrl').textContent = `${data.method} ${data.url}`;
    document.getElementById('requestHeaders').textContent = formatHeaders(data.request_headers);
    document.getElementById('requestBody').textContent = formatBody(data.request_body);

    // Response tab
    const statusEl = document.getElementById('detailStatus');
    statusEl.innerHTML = `<span class="${getStatusClass(data.status_code)}">${data.status_code}</span> - ${formatDuration(data.duration)}`;
    document.getElementById('responseHeaders').textContent = formatHeaders(data.response_headers);
    document.getElementById('responseBody').textContent = formatBody(data.response_body);
}


// ===== Load History =====

async function loadHistory() {
    try {
        const response = await fetch('/api/requests');
        allRequests = await response.json();
        renderTable(allRequests);
    } catch (err) {
        console.error('Error loading history:', err);
    }
}


// ===== WebSocket (real-time) =====

const socket = io();

socket.on('connect', () => {
    statusDot.classList.remove('disconnected');
    statusText.textContent = 'Connected';
});

socket.on('disconnect', () => {
    statusDot.classList.add('disconnected');
    statusText.textContent = 'Disconnected';
});

socket.on('new_request', (data) => {
    allRequests.unshift(data);
    renderTable(allRequests);
});


// ===== Filter =====

filterInput.addEventListener('input', () => {
    renderTable(allRequests);
});


// ===== Clear =====

clearBtn.addEventListener('click', async () => {
    if (!confirm('Clear all history?')) return;
    try {
        await fetch('/api/requests/clear', { method: 'POST' });
        allRequests = [];
        selectedRequestId = null;
        renderTable(allRequests);
        document.querySelector('.detail-placeholder').style.display = 'flex';
        detailContent.style.display = 'none';
    } catch (err) {
        console.error('Error clearing history:', err);
    }
});


// ===== Init =====

loadHistory();
```

## Claude 14/12

Demande : Aide moi à faire la page (onglet) du Repeater sur le serveur Web (html/css/js) et branche tout au code.
Gardé : 3 fichiers -> index.html + style.css +

```js

document.getElementById('repeaterSendBtn').addEventListener('click', async () => {
    const method = document.getElementById('repeaterMethod').value;
    const url = document.getElementById('repeaterUrl').value;
    const headersText = document.getElementById('repeaterHeaders').value;
    const body = document.getElementById('repeaterBody').value;

    if (!url) {
        alert('Enter a URL');
        return;
    }

    const sendBtn = document.getElementById('repeaterSendBtn');
    sendBtn.disabled = true;
    sendBtn.textContent = 'Sending...';

    try {
        const headers = parseHeadersText(headersText);

        const response = await fetch('/api/repeater', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ method, url, headers, body: body || null }),
        });

        const result = await response.json();
        showRepeaterResponse(result);
    } catch (err) {
        console.error('Repeater error:', err);
        alert('Error sending request: ' + err.message);
    } finally {
        sendBtn.disabled = false;
        sendBtn.textContent = 'Send';
    }
});

function showRepeaterResponse(result) {
    document.getElementById('repeaterResponsePlaceholder').style.display = 'none';
    document.getElementById('repeaterResponseContent').style.display = 'block';

    const infoEl = document.getElementById('repeaterResponseInfo');
    if (result.error) {
        infoEl.innerHTML = `<span class="status-code status-5xx">Error: ${escapeHtml(result.error)}</span>`;
    } else {
        infoEl.innerHTML = `<span class="${getStatusClass(result.status_code)}">${result.status_code}</span> <span class="${getDurationClass(result.duration)}">${formatDuration(result.duration)}</span>`;
    }

    document.getElementById('repeaterResponseHeaders').textContent = formatHeaders(result.headers);
    document.getElementById('repeaterResponseBody').textContent = formatBody(result.body);
}
```

## Claude 14/12

Demande : Fais moi la page html de l'onglet Fuzzer et branche le avec mon code et mes endpoints API.
Gardé : Modification du fichier index.html, du fichier style.css et du fichier app.js -> Fonctionnel

## Claude 14/12

Demande : Tu peux m'aider à comprendre comment je pourrais faire l'intercept sur le Proxy.
Gardé :

Il faut ajouter la logique d'intercept dans le fichier du Proxy -> "/proxy/engine.py".
Trois méthodes de l'objet HTTPFlow :
- flow.intercept() -> Evite que la requête parte directement au serveur et donc permet de l'intercepter pour modifier ses attributs
- flow.resume() -> Permet de forward
- flow.kill() -> Permet de drop
Stocker les flows dans un dictionnaire par leur ID
Créer une méthode dans WebApp pour attribuer l'instance du proxy directement au code de WebApp, pour par la suite pouvoir appeler les méthodes du proxy pour forward et drop les paquets lors d'une requête sur l'API.

## Claude 14/12

Demande : Attaquons le frontend pour l'onglet intercept je viens de finir le code. Tu peux donc me faire une page html css js branchée à mon code ? Tout fonctionne par le biai d'endpoints, comme pour les autres modules.
Gardé : Modification du fichier index.html, du fichier style.css et du fichier app.js -> Fonctionnel
