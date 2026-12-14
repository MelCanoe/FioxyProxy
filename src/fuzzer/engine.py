# ===== Imports =====

import httpx
from time import time


# ===== Classes =====

class Fuzzer:
    def __init__(self):
        self.running = False
        self.results = []

    def run(
            self,
            method, url,
            headers=None, body=None,
            positions=None, payloads=None,
            callback=None
    ) -> None:
        self.running = True
        self.results = []

        for i, payload in enumerate(payloads):
            if not self.running:
                break

            if "$" in url:
                fuzzedUrl = url.replace("$", payload)
            else:
                fuzzedUrl = url

            if body and "$" in body:
                fuzzedBody = body.replace("$", payload)
            else:
                fuzzedBody = body

            fuzzedHeaders = {}
            if headers:
                for key, value in headers.items():
                    if "$" in value:
                        fuzzedHeaders[key] = value.replace("$", payload)
                    else:
                        fuzzedHeaders[key] = value

            try:
                startTime = time()
                response = httpx.request(
                    method=method,
                    url=fuzzedUrl,
                    headers=fuzzedHeaders,
                    content=fuzzedBody,
                    timeout=30,
                    verify=False
                )
                duration = time() - startTime

                result = {
                    "index": i,
                    "payload": payload,
                    "status_code": response.status_code,
                    "length": len(response.content),
                    "duration": round(duration, 3),
                    "error": None
                }

            except httpx.RequestError as e:
                result = {
                    "index": i,
                    "payload": payload,
                    "status_code": None,
                    "length": 0,
                    "duration": 0,
                    "error": str(e)
                }

            self.results.append(result)

            if callback:
                callback(result)

        self.running = False
        return self.results

    def stop(self):
        self.running = False
