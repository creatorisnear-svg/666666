import requests
from requests.exceptions import ProxyError, ConnectionError as ReqConnError
import config

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
}

def _get_proxies():
    if config.USE_VPN:
        return config.VPN_PROXY
    return None

def _request(method, url, **kwargs):
    proxies = _get_proxies()
    try:
        resp = method(url, proxies=proxies, timeout=20, headers=HEADERS, **kwargs)
        return resp
    except ProxyError:
        raise ConnectionError(
            f"VPN proxy error — make sure your VPN is connected and the proxy is "
            f"listening at {list(config.VPN_PROXY.values())[0]}.\n"
            f"Edit config.py to change the proxy address or set USE_VPN = False to bypass."
        )
    except ReqConnError as e:
        raise ConnectionError(f"Connection failed: {e}")

def web_search(query: str) -> str:
    try:
        url = "https://html.duckduckgo.com/html/"
        resp = _request(requests.post, url, data={"q": query, "b": ""})
        resp.raise_for_status()
        from html.parser import HTMLParser

        class DDGParser(HTMLParser):
            def __init__(self):
                super().__init__()
                self.results = []
                self._in_result = False
                self._current = {}

            def handle_starttag(self, tag, attrs):
                attrs = dict(attrs)
                if tag == "a" and "result__a" in attrs.get("class", ""):
                    self._in_result = True
                    self._current = {"href": attrs.get("href", "")}
                if tag == "a" and "result__snippet" in attrs.get("class", ""):
                    self._in_result = True

            def handle_data(self, data):
                if self._in_result:
                    self._current["text"] = self._current.get("text", "") + data

            def handle_endtag(self, tag):
                if tag == "a" and self._in_result:
                    if self._current.get("text", "").strip():
                        self.results.append(self._current)
                    self._in_result = False
                    self._current = {}

        parser = DDGParser()
        parser.feed(resp.text)
        results = parser.results[:8]
        if not results:
            import re
            snippets = re.findall(r'class="result__snippet"[^>]*>(.*?)</a>', resp.text, re.DOTALL)
            titles = re.findall(r'class="result__a"[^>]*>(.*?)</a>', resp.text, re.DOTALL)
            clean = lambda s: re.sub(r'<[^>]+>', '', s).strip()
            lines = []
            for i, (t, s) in enumerate(zip(titles[:8], snippets[:8]), 1):
                lines.append(f"{i}. {clean(t)}\n   {clean(s)}")
            return "\n\n".join(lines) if lines else "No results found."
        out = []
        for i, r in enumerate(results, 1):
            out.append(f"{i}. {r.get('text','').strip()}\n   {r.get('href','')}")
        return "\n\n".join(out)
    except ConnectionError as e:
        return f"ERROR: {e}"
    except Exception as e:
        return f"ERROR during search: {e}"

def web_fetch(url: str) -> str:
    try:
        url = url.strip().strip('"').strip("'")
        if not url.startswith("http"):
            url = "https://" + url
        resp = _request(requests.get, url)
        resp.raise_for_status()
        from html.parser import HTMLParser
        import re

        class TextExtractor(HTMLParser):
            def __init__(self):
                super().__init__()
                self.text = []
                self._skip = False

            def handle_starttag(self, tag, attrs):
                if tag in ("script", "style", "nav", "footer", "head"):
                    self._skip = True

            def handle_endtag(self, tag):
                if tag in ("script", "style", "nav", "footer", "head"):
                    self._skip = False

            def handle_data(self, data):
                if not self._skip:
                    stripped = data.strip()
                    if stripped:
                        self.text.append(stripped)

        extractor = TextExtractor()
        extractor.feed(resp.text)
        text = " ".join(extractor.text)
        text = re.sub(r'\s+', ' ', text).strip()
        if len(text) > 6000:
            text = text[:6000] + f"\n... [truncated, {len(text)} chars total]"
        return text if text else "(page appears empty or has no readable text)"
    except ConnectionError as e:
        return f"ERROR: {e}"
    except Exception as e:
        return f"ERROR fetching {url}: {e}"
