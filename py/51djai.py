# coding=utf-8
"""TEMP DIAGNOSTIC v3 - 2026-12-07. Restore from backup after diagnosis."""
import sys
import re

DIAG = []


def _mark(k, v):
    DIAG.append(str(k) + "=" + str(v))


try:
    import requests
except Exception as _e:
    requests = None

try:
    from pyquery import PyQuery as pq
except Exception as _e:
    pq = None
    _mark("PQIMP", "FAIL:" + type(_e).__name__)

try:
    from base.spider import Spider as _Base
except Exception as _e:
    _mark("BASE", "FAIL:" + type(_e).__name__)

    class _Base(object):
        headers = {}

        def fetch(self, url, headers=None, timeout=10, verify=False, **kw):
            return None


UA = "Mozilla/5.0 (Linux; Android 16; Pixel 8) AppleWebKit/537.36 Chrome/143.0.0.0 Mobile Safari/537.36"
FALLBACK = "https://873f8.dikclehn.cc/"
DIAG_CLASSES = [{"type_id": "diag", "type_name": "DIAG"}]


class Spider(_Base):
    def getName(self):
        return "51DJ-DIAG3"

    def init(self, extend=""):
        self.headers = {"User-Agent": UA}
        html = ""
        try:
            r = requests.get(FALLBACK, headers=self.headers, timeout=12, verify=False)
            html = r.text
            _mark("LEN", str(len(html)))
        except Exception as _e:
            _mark("GET", "FAIL:" + type(_e).__name__)

        if not html:
            _mark("HTML", "empty")
            return

        try:
            d = pq(html)
            _mark("PQINIT", "ok")
        except Exception as _e:
            _mark("PQINIT", "ERR:" + type(_e).__name__)
        try:
            sel = pq(html)(".hg-card-grid .hg-drama-card")
            _mark("PQSEL", str(len(sel)))
        except Exception as _e:
            _mark("PQSEL", "ERR:" + type(_e).__name__)
        try:
            n = 0
            for _c in pq(html)(".hg-card-grid .hg-drama-card").items():
                n += 1
            _mark("PQITEM", str(n))
        except Exception as _e:
            _mark("PQITEM", "ERR:" + type(_e).__name__)
        try:
            t = pq(html)(".hg-drama-card__title a").eq(0).text()
            _mark("PQTEXT", str(len(t)))
        except Exception as _e:
            _mark("PQTEXT", "ERR:" + type(_e).__name__)

        try:
            cards = re.findall(r'<div class="hg-drama-card"[^>]*>', html)
            _mark("RE", str(len(cards)))
        except Exception as _e:
            _mark("RE", "ERR:" + type(_e).__name__)
        try:
            links = re.findall(r'class="hg-drama-card__cover-link" href="(/video/\d+/)"', html)
            _mark("RELINK", str(len(links)))
        except Exception as _e:
            _mark("RELINK", "ERR:" + type(_e).__name__)

    def _diag_list(self):
        out = []
        for i, line in enumerate(DIAG):
            out.append({"vod_id": "diag" + str(i), "vod_name": line,
                        "vod_pic": "", "vod_remarks": "D" + str(i)})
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
        pass
