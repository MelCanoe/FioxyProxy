// ===== State =====

let allRequests = [];
let selectedRequestId = null;
let currentDetailData = null;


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
        if (typeof headersJson === 'object' && headersJson !== null) {
            return Object.entries(headersJson)
                .map(([key, value]) => `${key}: ${value}`)
                .join('\n');
        }
        return headersJson || '(empty)';
    }
}

function formatBody(body) {
    if (!body) return '(empty)';

    try {
        const parsed = JSON.parse(body);
        return JSON.stringify(parsed, null, 2);
    } catch {
        return body;
    }
}

function parseHeadersText(text) {
    if (!text || !text.trim()) return {};
    const headers = {};
    text.split('\n').forEach(line => {
        const idx = line.indexOf(':');
        if (idx > 0) {
            const key = line.substring(0, idx).trim();
            const value = line.substring(idx + 1).trim();
            if (key) headers[key] = value;
        }
    });
    return headers;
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

    document.querySelectorAll('#requestTableBody tr').forEach(tr => {
        tr.classList.toggle('selected', Number(tr.dataset.id) === requestId);
    });

    try {
        const response = await fetch(`/api/requests/${requestId}`);
        const data = await response.json();
        currentDetailData = data;
        showDetail(data);
    } catch (err) {
        console.error('Error fetching request detail:', err);
    }
}

function showDetail(data) {
    document.querySelector('.detail-placeholder').style.display = 'none';
    detailContent.style.display = 'block';

    document.getElementById('detailUrl').textContent = `${data.method} ${data.url}`;
    document.getElementById('requestHeaders').textContent = formatHeaders(data.request_headers);
    document.getElementById('requestBody').textContent = formatBody(data.request_body);

    const statusEl = document.getElementById('detailStatus');
    statusEl.innerHTML = `<span class="${getStatusClass(data.status_code)}">${data.status_code}</span> - ${formatDuration(data.duration)}`;
    document.getElementById('responseHeaders').textContent = formatHeaders(data.response_headers);
    document.getElementById('responseBody').textContent = formatBody(data.response_body);
}


// ===== Send to Repeater =====

document.getElementById('sendToRepeaterBtn').addEventListener('click', () => {
    if (!currentDetailData) return;

    document.getElementById('repeaterMethod').value = currentDetailData.method;
    document.getElementById('repeaterUrl').value = currentDetailData.url;
    document.getElementById('repeaterHeaders').value = formatHeaders(currentDetailData.request_headers);
    document.getElementById('repeaterBody').value = currentDetailData.request_body || '';

    // Switch to Repeater tab
    document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
    document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
    document.querySelector('[data-tab="repeater"]').classList.add('active');
    document.getElementById('tab-repeater').classList.add('active');
});


// ===== Repeater =====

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


// ===== Intercept =====

let interceptEnabled = false;
let interceptQueue = [];
let currentInterceptFlow = null;

document.getElementById('intercept-toggle').addEventListener('click', () => {
    fetch('/api/intercept/toggle', { method: 'POST' })
        .then(res => res.json())
        .then(data => {
            interceptEnabled = data.status === 'enabled';
            const btn = document.getElementById('intercept-toggle');
            if (interceptEnabled) {
                btn.textContent = 'Intercept is ON';
                btn.className = 'btn btn-intercept-on';
            } else {
                btn.textContent = 'Intercept is OFF';
                btn.className = 'btn btn-intercept-off';
                // Clear queue
                interceptQueue = [];
                currentInterceptFlow = null;
                document.getElementById('intercept-view').style.display = 'none';
                document.getElementById('intercept-empty').style.display = 'flex';
                document.getElementById('intercept-queue').textContent = '';
            }
        });
});

socket.on('intercepted_request', (data) => {
    interceptQueue.push(data);
    updateInterceptQueue();
    if (!currentInterceptFlow) {
        showNextIntercept();
    }
});

function updateInterceptQueue() {
    const el = document.getElementById('intercept-queue');
    if (interceptQueue.length > 0 || currentInterceptFlow) {
        const total = interceptQueue.length + (currentInterceptFlow ? 1 : 0);
        el.textContent = `${total} request${total > 1 ? 's' : ''} in queue`;
    } else {
        el.textContent = '';
    }
}

function showNextIntercept() {
    if (interceptQueue.length === 0) {
        currentInterceptFlow = null;
        document.getElementById('intercept-view').style.display = 'none';
        document.getElementById('intercept-empty').style.display = 'flex';
        document.getElementById('intercept-empty').querySelector('p').textContent = 'Waiting for requests...';
        updateInterceptQueue();
        return;
    }

    currentInterceptFlow = interceptQueue.shift();
    document.getElementById('intercept-empty').style.display = 'none';
    document.getElementById('intercept-view').style.display = 'flex';

    document.getElementById('intercept-method').value = currentInterceptFlow.method;
    document.getElementById('intercept-url').value = currentInterceptFlow.url;
    document.getElementById('intercept-headers').value = Object.entries(currentInterceptFlow.headers)
        .map(([k, v]) => `${k}: ${v}`).join('\n');
    document.getElementById('intercept-body').value = currentInterceptFlow.body || '';

    updateInterceptQueue();
}

document.getElementById('intercept-forward').addEventListener('click', () => {
    if (!currentInterceptFlow) return;

    const method = document.getElementById('intercept-method').value;
    const url = document.getElementById('intercept-url').value;
    const headersText = document.getElementById('intercept-headers').value;
    const body = document.getElementById('intercept-body').value;
    const headers = parseHeadersText(headersText);

    const modifications = {
        method: method,
        url: url,
        headers: headers,
        body: body
    };

    fetch('/api/intercept/forward', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            flow_id: currentInterceptFlow.flow_id,
            modifications: modifications
        })
    });

    showNextIntercept();
});

document.getElementById('intercept-drop').addEventListener('click', () => {
    if (!currentInterceptFlow) return;

    fetch('/api/intercept/drop', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ flow_id: currentInterceptFlow.flow_id })
    });

    showNextIntercept();
});


// ===== Fuzzer =====

let fuzzerCount = 0;

document.getElementById('fuzzer-start').addEventListener('click', () => {
    const method = document.getElementById('fuzzer-method').value;
    const url = document.getElementById('fuzzer-url').value;
    const headersText = document.getElementById('fuzzer-headers').value;
    const body = document.getElementById('fuzzer-body').value;
    const payloadText = document.getElementById('fuzzer-payload-list').value;

    if (!url) return alert('URL is required');

    const payloads = payloadText.split('\n').filter(p => p.trim() !== '');
    if (payloads.length === 0) return alert('Add at least one payload');

    const headers = parseHeadersText(headersText);

    // Reset
    fuzzerCount = 0;
    document.getElementById('fuzzer-table-body').innerHTML = '';
    document.getElementById('fuzzer-start').disabled = true;
    document.getElementById('fuzzer-stop').disabled = false;
    document.getElementById('fuzzer-progress').textContent = `0 / ${payloads.length}`;

    fetch('/api/fuzzer/start', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ method, url, headers, body: body || null, payloads })
    });
});

document.getElementById('fuzzer-stop').addEventListener('click', () => {
    fetch('/api/fuzzer/stop', { method: 'POST' });
    document.getElementById('fuzzer-start').disabled = false;
    document.getElementById('fuzzer-stop').disabled = true;
    document.getElementById('fuzzer-progress').textContent += ' (stopped)';
});

socket.on('fuzzer_result', (result) => {
    fuzzerCount++;
    const tbody = document.getElementById('fuzzer-table-body');
    const row = document.createElement('tr');

    const statusClass = result.status_code
        ? (result.status_code < 300 ? 'status-2xx' : result.status_code < 400 ? 'status-3xx' : result.status_code < 500 ? 'status-4xx' : 'status-5xx')
        : '';

    row.innerHTML = `
        <td>${result.index}</td>
        <td>${escapeHtml(result.payload)}</td>
        <td><span class="status-code ${statusClass}">${result.status_code ?? '-'}</span></td>
        <td>${result.length}</td>
        <td>${result.duration}s</td>
        <td class="error-cell">${result.error ? escapeHtml(result.error) : ''}</td>
    `;
    tbody.appendChild(row);

    const total = document.getElementById('fuzzer-progress').textContent.split('/')[1]?.trim();
    document.getElementById('fuzzer-progress').textContent = `${fuzzerCount} / ${total}`;

    if (fuzzerCount >= parseInt(total)) {
        document.getElementById('fuzzer-start').disabled = false;
        document.getElementById('fuzzer-stop').disabled = true;
        document.getElementById('fuzzer-progress').textContent += ' (done)';
    }
});


// ===== Init =====

loadHistory();
