# coding=utf-8
"""TEMP DIAGNOSTIC v2 - 2026-12-07. Restore from backup after diagnosis."""
import sys
import json
import re
import time
import urllib.parse

DIAG = []


def _mark(k, v):
    DIAG.append(str(k) + "=" + str(v))


try:
    import requests
except Exception as _e:
    requests = None
    _mark("REQ", "FAIL:" + type(_e).__name__)

try:
    from pyquery import PyQuery as pq
except Exception as _e:
    pq = None
    _mark("PQ", "FAIL:" + type(_e).__name__)

try:
    from base.spider import Spider as _Base
except Exception as _e:
    _mark("BASE", "FAIL:" + type(_e).__name__)

    class _Base(object):
        headers = {}

        def fetch(self, url, headers=None, timeout=10, verify=False, **kw):
            return None


UA = "Mozilla/5.0 (Linux; Android 16; Pixel 8) AppleWebKit/537.36 Chrome/143.0.0.0 Mobile Safari/537.36"
FALLBACK = ["https://873f8.dikclehn.cc/", "https://ceiling.sysrycady.com/"]
DIAG_CLASSES = [{"type_id": "diag", "type_name": "DIAG"}]
NAME = "\u0035\u0031\u77ed\u5267"


class Spider(_Base):
    def getName(self):
        return "51DJ-DIAG2"

    def init(self, extend=""):
        self.headers = {"User-Agent": UA}
        self.host = FALLBACK[0]
        html = ""
        try:
            r = requests.get(FALLBACK[0], headers=self.headers, timeout=12, verify=False)
            _mark("CODE", str(r.status_code))
            html = r.text
            _mark("LEN", str(len(html)))
        except Exception as _e:
            _mark("GET", "FAIL:" + type(_e).__name__ + ":" + str(_e)[:30])

        if html:
            try:
                _mark("GRID", "Y" if "hg-card-grid" in html else "N")
            except Exception as _e:
                _mark("GRID", "ERR:" + type(_e).__name__)
            try:
                _mark("CN", str(html.count("hg-drama-card")))
            except Exception as _e:
                _mark("CN", "ERR:" + type(_e).__name__)
            try:
                _mark("NAME", "Y" if NAME in html[:20000] else "N")
            except Exception as _e:
                _mark("NAME", "ERR:" + type(_e).__name__)
            try:
                alive = ("hg-card-grid" in html and html.count("hg-drama-card") >= 5
                         and NAME in html[:20000])
                _mark("ALIVE", "Y" if alive else "N")
            except Exception as _e:
                _mark("ALIVE", "ERR:" + type(_e).__name__)
            try:
                n = len(pq(html)(".hg-card-grid .hg-drama-card"))
                _mark("PARSE", str(n))
            except Exception as _e:
                _mark("PARSE", "ERR:" + type(_e).__name__)
        else:
            _mark("HTML", "empty")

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
        pass
