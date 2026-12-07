# coding=utf-8
"""TEMP DIAGNOSTIC BUILD - 2026-12-07. Restore from backup after diagnosis."""
import sys
import json
import re
import time
import urllib.parse

DIAG = []


def _mark(k, v):
    DIAG.append(str(k) + "=" + str(v))


try:
    _mark("PY", ".".join(str(x) for x in sys.version_info[:3]))
except Exception as _e:
    _mark("PY", "ERR:" + type(_e).__name__)

try:
    import requests
    _mark("REQ", "ok")
except Exception as _e:
    requests = None
    _mark("REQ", "FAIL:" + type(_e).__name__)

try:
    from pyquery import PyQuery as pq
    _mark("PQ", "ok")
except Exception as _e:
    pq = None
    _mark("PQ", "FAIL:" + type(_e).__name__)

try:
    from base.spider import Spider as _Base
    _mark("BASE", "ok")
except Exception as _e:
    _mark("BASE", "FAIL:" + type(_e).__name__)

    class _Base(object):
        headers = {}

        def fetch(self, url, headers=None, timeout=10, verify=False, **kw):
            return None

        def getProxyUrl(self):
            return ""


UA = "Mozilla/5.0 (Linux; Android 16; Pixel 8) AppleWebKit/537.36 Chrome/143.0.0.0 Mobile Safari/537.36"
FALLBACK = ["https://873f8.dikclehn.cc/", "https://ceiling.sysrycady.com/"]
DIAG_CLASSES = [{"type_id": "diag", "type_name": "DIAG"}]


class Spider(_Base):
    def getName(self):
        return "51DJ-DIAG"

    def init(self, extend=""):
        self.headers = {"User-Agent": UA}
        self.host = FALLBACK[0]
        try:
            self.session = requests.Session() if requests else None
            _mark("SESSION", "ok" if self.session else "none")
        except Exception as _e:
            self.session = None
            _mark("SESSION", "FAIL:" + type(_e).__name__)

        # 1) direct requests.get homepage
        try:
            if requests:
                r = requests.get(FALLBACK[0], headers=self.headers, timeout=10, verify=False)
                _mark("RGET", str(r.status_code) + "/L" + str(len(r.content)))
                _mark("GRID", "Y" if "hg-card-grid" in r.text else "N")
            else:
                _mark("RGET", "noreq")
        except Exception as _e:
            _mark("RGET", "FAIL:" + type(_e).__name__ + ":" + str(_e)[:40])

        # 2) self.fetch from base.spider
        try:
            r2 = self.fetch(FALLBACK[0], headers=self.headers, timeout=10, verify=False)
            if r2 is None:
                _mark("FETCH", "none")
            else:
                _mark("FETCH", str(r2.status_code) + "/L" + str(len(r2.content)))
        except Exception as _e:
            _mark("FETCH", "FAIL:" + type(_e).__name__ + ":" + str(_e)[:40])

        # 3) publish page
        try:
            if requests:
                r3 = requests.get("https://51dj20.com/", headers=self.headers, timeout=10, verify=False)
                _mark("PUB", str(r3.status_code) + "/L" + str(len(r3.content)))
        except Exception as _e:
            _mark("PUB", "FAIL:" + type(_e).__name__ + ":" + str(_e)[:40])

    def _diag_list(self):
        out = []
        for i, line in enumerate(DIAG):
            out.append({
                "vod_id": "diag" + str(i),
                "vod_name": line,
                "vod_pic": "",
                "vod_remarks": "D" + str(i),
            })
        return out

    def homeContent(self, filter):
        return {"class": DIAG_CLASSES, "filters": {}, "list": self._diag_list()}

    def homeVideoContent(self):
        return {"list": self._diag_list()}

    def categoryContent(self, cid, pg, filter, extend):
        return {"list": self._diag_list(), "page": 1, "pagecount": 1, "limit": 20, "total": len(DIAG)}

    def detailContent(self, ids):
        return {"list": []}

    def searchContent(self, key, quick, pg="1"):
        return {"list": self._diag_list(), "page": 1, "pagecount": 1, "limit": 20, "total": len(DIAG)}

    def playerContent(self, flag, id, vipFlags):
        return {"parse": 0, "url": "", "header": ""}

    def localProxy(self, param):
        return [404, "text/plain", "", {}]

    def destroy(self):
        try:
            self.session.close()
        except Exception:
            pass
