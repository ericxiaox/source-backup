# coding=utf-8
"""TEMP DIAGNOSTIC - library probe on real device. 2026-12-07. Delete after probe."""
import sys

DIAG = []


def _mark(k, v):
    DIAG.append(str(k) + "=" + str(v))


_mark("PY", sys.version_info[0])
try:
    from base.spider import Spider as _Base
except Exception as _e:
    _mark("BASE", "FAIL:" + type(_e).__name__)

    class _Base(object):
        headers = {}

        def fetch(self, url, headers=None, timeout=10, verify=False, **kw):
            return None


SAMPLE = '<html><body><div class="a"><span class="t">Hello</span></div><div class="a"><span class="t">World</span></div></body></html>'

# --- pyquery: import / construct / select / attr / text / items / eq ---
try:
    from pyquery import PyQuery as pq
    _mark("PQIMP", "ok")
    try:
        d = pq(SAMPLE)
        _mark("PQINIT", "ok")
    except Exception as _e:
        _mark("PQINIT", "ERR:" + type(_e).__name__)
    try:
        sel = pq(SAMPLE)(".a")
        _mark("PQSEL", str(len(sel)))
    except Exception as _e:
        _mark("PQSEL", "ERR:" + type(_e).__name__)
    try:
        n = 0
        for _c in pq(SAMPLE)(".a").items():
            n += 1
        _mark("PQITEM", str(n))
    except Exception as _e:
        _mark("PQITEM", "ERR:" + type(_e).__name__)
    try:
        v = pq(SAMPLE)(".t").eq(0).text()
        _mark("PQTEXT", "ok" if len(str(v)) > 0 else "empty")
    except Exception as _e:
        _mark("PQTEXT", "ERR:" + type(_e).__name__)
except Exception as _e:
    _mark("PQIMP", "FAIL:" + type(_e).__name__)

# --- lxml: import / HTML / xpath / attr / text ---
try:
    from lxml import etree
    _mark("LXMLIMP", "ok")
    try:
        root = etree.HTML(SAMPLE)
        _mark("LXMLHTML", "ok" if root is not None else "none")
    except Exception as _e:
        _mark("LXMLHTML", "ERR:" + type(_e).__name__)
    try:
        root = etree.HTML(SAMPLE)
        r = root.xpath('//div[@class="a"]')
        _mark("LXMLXP", str(len(r)))
    except Exception as _e:
        _mark("LXMLXP", "ERR:" + type(_e).__name__)
    try:
        root = etree.HTML(SAMPLE)
        r = root.xpath('//span[@class="t"]/text()')
        _mark("LXMLTXT", str(len(r)))
    except Exception as _e:
        _mark("LXMLTXT", "ERR:" + type(_e).__name__)
except Exception as _e:
    _mark("LXMLIMP", "FAIL:" + type(_e).__name__)

# --- bs4: import / html.parser / lxml parser / find_all ---
try:
    from bs4 import BeautifulSoup
    _mark("BS4IMP", "ok")
    try:
        s = BeautifulSoup(SAMPLE, "html.parser")
        _mark("BS4HP", str(len(s.find_all("div"))))
    except Exception as _e:
        _mark("BS4HP", "ERR:" + type(_e).__name__)
    try:
        s = BeautifulSoup(SAMPLE, "lxml")
        _mark("BS4LX", str(len(s.find_all("div"))))
    except Exception as _e:
        _mark("BS4LX", "ERR:" + type(_e).__name__)
except Exception as _e:
    _mark("BS4IMP", "FAIL:" + type(_e).__name__)

# --- Crypto (pycryptodome) ---
try:
    from Crypto.Cipher import AES
    _mark("CRYPTO", "ok")
except Exception as _e:
    _mark("CRYPTO", "FAIL:" + type(_e).__name__)

DIAG_CLASSES = [{"type_id": "probe", "type_name": "PROBE"}]


class Spider(_Base):
    def getName(self):
        return "LIB-PROBE"

    def init(self, extend=""):
        self.headers = {}

    def _list(self):
        out = []
        for i, line in enumerate(DIAG):
            out.append({"vod_id": "p" + str(i), "vod_name": line,
                        "vod_pic": "", "vod_remarks": "P" + str(i)})
        return out

    def homeContent(self, filter):
        return {"class": DIAG_CLASSES, "filters": {}, "list": self._list()}

    def homeVideoContent(self):
        return {"list": self._list()}

    def categoryContent(self, cid, pg, filter, extend):
        return {"list": self._list(), "page": 1, "pagecount": 1, "limit": 20, "total": len(DIAG)}

    def detailContent(self, ids):
        return {"list": []}

    def searchContent(self, key, quick, pg="1"):
        return {"list": self._list(), "page": 1, "pagecount": 1, "limit": 20, "total": len(DIAG)}

    def playerContent(self, flag, id, vipFlags):
        return {"parse": 0, "url": "", "header": ""}

    def localProxy(self, param):
        return [404, "text/plain", "", {}]

    def destroy(self):
        pass
