# ===== Imports =====

import httpx


# ===== Classes =====

class Repeater:
    def send(
            self, method: str,
            url: str, headers: dict = None, body: str = None
    ) -> dict:
        try:
            response = httpx.request(
                method=method,
                url=url,
                headers=headers,
                content=body,
                timeout=30,
                verify=False
            )

            return {
                'status_code': response.status_code,
                'headers': dict(response.headers),
                'body': response.text,
                'duration': response.elapsed.total_seconds()
            }

        except httpx.RequestError as e:
            return {
                'error': str(e),
                'status_code': None,
                'headers': {},
                'body': '',
                'duration': 0
            }
