# coding=utf-8
"""TEMP DIAGNOSTIC v2 - big synthetic page parse probe. 2026-12-07. Delete after probe."""
import sys

DIAG = []


def _mark(k, v):
    DIAG.append(str(k) + "=" + str(v))


_mark("PY", sys.version_info[0])
try:
    from pyquery import PyQuery as pq
    _mark("PQIMP", "ok")
except Exception as _e:
    pq = None
    _mark("PQIMP", "FAIL:" + type(_e).__name__)
try:
    from lxml import etree
    _mark("LXIMP", "ok")
except Exception as _e:
    etree = None
    _mark("LXIMP", "FAIL:" + type(_e).__name__)
try:
    from bs4 import BeautifulSoup
    _mark("BSIMP", "ok")
except Exception as _e:
    BeautifulSoup = None
    _mark("BSIMP", "FAIL:" + type(_e).__name__)

# \u5408\u6210\u5927\u9875\u9762\uff1a\u7eaf\u91cd\u590d div/span \u6807\u7b7e\uff0c\u65e0\u4efb\u4f55\u7ad9\u70b9\u5185\u5bb9
UNIT = '<div class="hg-card"><span class="hg-t">abcdefghijklmnopqrstuvwxyz</span></div>'


def _big(n):
    return "<html><body>" + UNIT * n + "</body></html>"


for n in (40, 400, 1200):
    html = _big(n)
    tag = "N" + str(len(html) // 1024) + "K"
    if pq is not None:
        try:
            d = pq(html)
            sel = d(".hg-card")
            _mark("PQ" + tag, "ok/" + str(len(sel)))
        except Exception as _e:
            _mark("PQ" + tag, "ERR:" + type(_e).__name__)
    if etree is not None:
        try:
            root = etree.HTML(html)
            r = root.xpath('//div[@class="hg-card"]')
            _mark("LX" + tag, "ok/" + str(len(r)))
        except Exception as _e:
            _mark("LX" + tag, "ERR:" + type(_e).__name__)
    if BeautifulSoup is not None:
        try:
            s = BeautifulSoup(html, "html.parser")
            r = s.find_all("div", class_="hg-card")
            _mark("BS" + tag, "ok/" + str(len(r)))
        except Exception as _e:
            _mark("BS" + tag, "ERR:" + type(_e).__name__)

try:
    from base.spider import Spider as _Base
except Exception as _e:
    _mark("BASE", "FAIL:" + type(_e).__name__)

    class _Base(object):
        headers = {}

        def fetch(self, url, headers=None, timeout=10, verify=False, **kw):
            return None


DIAG_CLASSES = [{"type_id": "probe", "type_name": "PROBE"}]


class Spider(_Base):
    def getName(self):
        return "LIB-PROBE2"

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
