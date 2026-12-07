# coding=utf-8
"""
51\u77ed\u5267 AI \u7248 \u2014\u2014 2026-11-14 \u6309\u7ad9\u65b9 2026-11-12 \u5927\u6539\u7248\u6574\u5957\u91cd\u5199\u3002

\u65e7\u7248\uff08Nuxt SSR\uff09\u5df2\u5168\u90e8\u4f5c\u5e9f\uff1a
  - \u65e7\u8def\u5f84 rank-drama/week/\u3001explore-drama/\u3001drama-detail/\u3001play/\u3001search-drama/ \u5168 404\uff1b
  - \u65e7\u6570\u636e\u8f7d\u4f53 <script id=\"__NUXT_DATA__\"> \u5df2\u4e0d\u5b58\u5728 \u21d2 \u539f\u89e3\u6790\u5668\u6052 0 \u6761\uff08\u4f53\u68c0\u5b9e\u6d4b\uff09\u3002
  - \u8fde\u5e26\u5e9f\u5f03\uff1aAES \u56fe\u5e8a\u89e3\u5bc6\u3001\u52a0\u5bc6 API\u3001\u5f39\u5e55 XML\u3001\u672c\u5730\u56fe\u7247\u6620\u5c04\u6587\u4ef6\u3002

\u65b0\u7248\uff08\u670d\u52a1\u7aef\u6e32\u67d3 HTML\uff09\uff1a
  - \u680f\u76ee /recommend/{pg}/\u3001/newest/{pg}/\u3001/ai-duanju/{pg}/\u3001/ai-manju/{pg}/ \u2026
    /tag/{slug}/ \u7684\u5206\u9875\u5374\u662f /tag/{slug}/page/{pg}/\uff08\u4e0e\u680f\u76ee\u4e0d\u540c\uff0c\u522b\u7167\u6284\uff09\u3002
  - \u5217\u8868\u5361\u7247 .hg-card-grid .hg-drama-card\uff08\u6bcf\u9875 20 \u6761\uff09\u3002\u641c\u7d22\u5efa\u8bae\u5f39\u5c42\u3001\u4fa7\u680f\u63a8\u8350\u91cc\u7684
    \u540c\u540d\u5361\u7247\u4e0d\u5728 .hg-card-grid \u5185\uff0c\u7528\u5bb9\u5668\u9650\u5b9a\u5373\u5929\u7136\u6392\u9664\uff0c\u4e0d\u80fd\u5168\u9875\u626b\u3002
    \u6392\u884c\u699c\u9875 /ranks/hot/ \u53e6\u7528 .hg-rank-item\uff0825 \u6761\uff0c\u65e0\u5206\u9875\uff09\u3002
  - \u6807\u9898 <a> \u5185\u6df7\u6709 <span class=\"sr-only\">\u5168\u96c6\u5728\u7ebf\u89c2\u770b</span>\uff0c\u53d6 a[0].text \u624d\u5e72\u51c0\u3002
  - \u8be6\u60c5\u5373\u64ad\u653e\u9875 /video/{id}/\uff0c\u7b2c N \u96c6 /video/{id}/ep-{N}/\u3002
    <script id=\"videoInitialData\" type=\"application/json\"> \u5185\u542b
      title / coverSrc / description / tags / tracking.total_episode /
      epPlaySrcs\uff08\u5f53\u524d\u96c6 \u00b11 \u7684\u6ed1\u52a8\u7a97\u53e3\uff0c\u6700\u591a 3 \u6761\uff09/ videoSrc\uff08\u5f53\u524d\u96c6\u76f4\u94fe\uff0c\u5e26\u65f6\u6548\u7968\u636e\uff09\u3002
    \u21d2 \u6bcf\u96c6\u5728\u81ea\u5df1\u7684\u96c6\u9875\u53d6 videoSrc\uff1b\u7f3a\u76f4\u94fe\u65f6\u539f\u6837\u8fd4\u56de\u96c6\u9875\u5730\u5740\u5e76\u6253\u65e5\u5fd7\uff0c
      \U0001f6a9 \u7edd\u4e0d\u515c\u5e95\u5230\u7b2c\u4e00\u96c6\uff082026-10-26 \u65e7\u7248\u8840\u6559\u8bad\uff09\u3002
  - \u641c\u7d22\u5fc5\u987b\u8d70\u9759\u6001\u8def\u5f84 /search/keyword/{\u8bcd}/{pg}/\u3002
    /search/?q= \u53ea\u662f\u8df3\u8f6c\u5165\u53e3\uff0cCloudFront \u7f13\u5b58\u5ffd\u7565 query string\uff0c\u5b9e\u6d4b\u8bf7\u6c42\u300c\u4e3d\u6625\u9662\u300d
    \u4f1a\u62ff\u5230\u300c\u6559\u5b66 \u7b2c2\u9875\u300d\u7684\u7ed3\u679c\uff1b\u4e14 301 \u76ee\u6807\u7531 cookie \u51b3\u5b9a \u21d2 \u7edd\u4e0d\u53ef\u7528\u3002
    \u547d\u4e2d\u9875\u6709\u300c\u5171 N \u4e2a\u7ed3\u679c\u300d\uff1b\u65e0\u547d\u4e2d\u9875\u6ca1\u6709\u8fd9\u884c\uff0c\u5374\u585e 7 \u5f20\u300c\u731c\u4f60\u559c\u6b22\u300d\u5361 \u21d2 \u5fc5\u987b\u5148\u5224\u7a7a\u3002

\u5c01\u9762\uff082026-11-25 \u5b9a\u6848\uff09\uff1a
  - \u9875\u9762\u4e0a\u7684 <img data-src> \u6307\u5411\u56fe\u5e8a pic.mmgbaa.cn\uff0c\u53d6\u56de\u7684\u5b57\u8282\u662f **AES-128-CBC \u5bc6\u6587**
    \uff08\u524d\u7aef /static/web/js/plugins/crypto-worker.js \u7528 crypto-worker \u89e3\u5bc6\u540e\u518d\u8f6c blob\uff1b
     key/iv \u786c\u7f16\u7801\u5728 worker \u91cc\uff1af5d965df75336270 / 97b60394abc2fbe1\uff0cNoPadding + PKCS7 \u5c3e\u90e8\uff09\u3002
    \u58f3\u5b50\u76f4\u8fde\u53ea\u80fd\u62ff\u5230\u5bc6\u6587 \u21d2 \u5168\u90e8\u7834\u56fe\uff0c\u6d4f\u89c8\u5668\u76f4\u5f00\u540c\u6837\u89e3\u4e0d\u51fa\uff08\u5df2\u7528 Edge \u5b9e\u6d4b naturalWidth=0\uff09\u3002
  - \U0001f6a9 \u660e\u6587\u5165\u53e3\u5728\u7ad9\u65b9\u7ed9\u793e\u4ea4\u5e73\u53f0\u6293\u53d6\u7528\u7684\u5206\u4eab\u5c01\u9762\uff1a`{host}share/video/{id}/cover`\uff0c
    \u5b9e\u6d4b\u8fd4\u56de 420x600 image/jpeg\uff0c\u9996\u9875 33 \u4e2a ID **33/33 \u5168\u90e8\u53ef\u7528**\uff08\u5747\u503c 69KB\uff09\uff0c
    \u65e0\u9700\u7b7e\u540d/Referer\uff1b\u4e0d\u5b58\u5728\u7684 ID \u624d 404\u3002\u5217\u8868\u3001\u6392\u884c\u699c\u3001\u8be6\u60c5\u7edf\u4e00\u8d70\u5b83\u3002
  - \u4e0d\u8981\u9000\u56de data URI \u5185\u5d4c\uff1a\u89e3\u5bc6\u540e\u5747\u503c 353KB\uff08PNG \u5c01\u9762\u6700\u5927 970KB\uff09\uff0c20 \u6761\u5217\u8868\u8981 9MB\u3002

\u53d6\u57df\uff082026-11-14 \u5b9a\u6848\uff09\uff1a
  - \u53d1\u5e03\u9875 https://51dj20.com/ \u2192 \u8df3\u677f \u2192 Base64 \u89e3\u7801\u9875\u91cc\u5217\u7740\u771f\u5b9e\u56fa\u5b9a\u57df\u3002
  - \u65e7\u5b9e\u73b0\u9760 words.random() \u62fc\u300c\u968f\u673a\u524d\u7f00 + .henoceapn.cc\u300d\u57df\uff0c\u5b9e\u6d4b 8 \u4e2a\u5168\u90e8\u8fde\u4e0d\u4e0a
    \uff1d \u5047\u81ea\u6108\uff08\u6280\u80fd\u4e66 \u5171\u7528/03 \u00a7\u5341\uff09\uff1b\u73b0\u6539\u4e3a\u5148\u8bd5\u5185\u7f6e\u6d3b\u57df\uff0c\u5168\u6302\u624d\u4ece\u53d1\u5e03\u9875\u62bd\u94fe\u9010\u4e2a\u9a8c\u9996\u9875\u7279\u5f81\u3002
"""
import base64
import json
import re
import time
import urllib.parse

import html as _html
import requests
from base.spider import Spider

# 2026-12-07: \u771f\u673a py \u73af\u5883\u91cc pyquery \u6784\u9020\u6587\u6863\u5bf9\u8c61\u5931\u8d25(PQINIT=ERR\uff0c\u7591\u7f3a lxml)\uff0c
# \u5bfc\u81f4\u6240\u6709 pq() \u89e3\u6790\u629b\u5f02\u5e38\u88ab\u541e \u2192 \u9996\u9875\u767d\u5c4f\u3002\u6539\u4e3a\u7eaf\u6807\u51c6\u5e93\u6b63\u5219\u89e3\u6790\uff0c\u96f6\u7b2c\u4e09\u65b9\u4f9d\u8d56\u3002
try:
    from pyquery import PyQuery as pq
except Exception:
    pq = None


def _txt(s):
    """\u53bb\u6389 sr-only \u548c\u6240\u6709\u6807\u7b7e\uff0c\u8fd8\u539f\u5b9e\u4f53\uff0c\u53d6\u7eaf\u6587\u672c\u3002"""
    s = re.sub(r'<span class="sr-only">.*?</span>', '', str(s or ''), flags=re.S)
    s = re.sub(r'<[^>]+>', '', s)
    return _html.unescape(s).strip()


def _attr(tag, name):
    m = re.search(name + r'\s*=\s*"([^"]*)"', str(tag or ''))
    if m:
        return m.group(1)
    m = re.search(name + r"\s*=\s*'([^']*)'", str(tag or ''))
    return m.group(1) if m else ""

PUBLISH = "https://51dj20.com/"
# 2026-11-14 \u5b9e\u6d4b\u53ef\u8fbe\u3001\u4e14\u8fd4\u56de\u65b0\u7248 HTML \u7684\u56fa\u5b9a\u57df\uff08\u53d1\u5e03\u9875\u89e3\u7801\u5185\u5bb9\u91cc\u4e5f\u6709\u5176\u4e00\uff09
FALLBACK_HOSTS = [
    "https://873f8.dikclehn.cc/",
    "https://ceiling.sysrycady.com/",
]
_LAST_GOOD = ["", 0.0]      # [host, expire_ts]
_HOST_TTL = 600
_EP_CACHE = {}              # {sid: {ep: (ts, m3u8)}}
_EP_TTL = 300               # \u76f4\u94fe\u5e26 auth_key \u65f6\u6548\u7968\u636e\uff0c\u7f13\u5b58 5 \u5206\u949f\u540e\u91cd\u53d6

CLASSES = [
    {"type_id": "recommend",    "type_name": "\u63a8\u8350"},
    {"type_id": "newest",       "type_name": "\u6700\u65b0"},
    {"type_id": "rank_hot",     "type_name": "\u6392\u884c\u699c"},
    {"type_id": "ai_duanju",    "type_name": "AI\u77ed\u5267"},
    {"type_id": "ai_manju",     "type_name": "AI\u6f2b\u5267"},
    {"type_id": "ai_huanlian",  "type_name": "AI\u6362\u8138"},
    {"type_id": "ai_mogai",     "type_name": "AI\u9b54\u6539"},
    # 2026-11-25\uff1a\u539f tag_chengren(\u6210\u4eba) / tag_lunli(\u4f26\u7406) \u53cc\u53cc\u5931\u6548\u2014\u2014
    #   /tag/chengren/ \u662f**\u793e\u533a\u5e16\u5b50\u805a\u5408\u9875**\uff08h1\u300c#\u6210\u4eba\u300d\uff0c\u5361\u7247 0\uff09\uff0c\u4e0d\u662f\u77ed\u5267\u5217\u8868\uff1b
    #   /tag/lunli/ \u7ad9\u65b9\u6839\u672c\u6ca1\u8fd9\u4e2a slug\uff08404 \u9875\u4f1a\u585e 8 \u5f20\u63a8\u8350\u5361\uff0c\u770b\u7740\u50cf\u6709\u5185\u5bb9\uff09\u3002
    #   \u5df2\u6362\u6210\u7ad9\u65b9\u771f\u5b9e\u77ed\u5267\u6807\u7b7e yinluan / luanlun\uff0832 \u4e2a tag \u89c1\u9996\u9875\u6807\u7b7e\u533a\uff09\uff0c\u5747 27 \u5361\u3002
    {"type_id": "tag_yinluan",  "type_name": "\u6deb\u4e71\u6807\u7b7e"},
    {"type_id": "tag_luanlun",  "type_name": "\u4e71\u4f26\u6807\u7b7e"},
    {"type_id": "tag_doushi",   "type_name": "\u90fd\u5e02\u6807\u7b7e"},
]
CAT_PATH = {
    "recommend": "recommend",
    "newest": "newest",
    "rank_hot": "ranks/hot",
    "ai_duanju": "ai-duanju",
    "ai_manju": "ai-manju",
    "ai_huanlian": "ai-huanlian",
    "ai_mogai": "ai-mogai",
}


class Spider(Spider):
    def getName(self):
        return "51\u77ed\u5267"

    def init(self, extend=""):
        self.ua = "Mozilla/5.0 (Linux; Android 16; Pixel 8) AppleWebKit/537.36 Chrome/143.0.0.0 Mobile Safari/537.36"
        self.headers = {
            "User-Agent": self.ua,
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Language": "zh-CN,zh;q=0.9",
        }
        self.session = requests.Session()
        self.host = FALLBACK_HOSTS[0]
        self._resolve_domain()
        self.headers["Referer"] = self.host

    # ---------- \u53d6\u57df ----------
    def _alive(self, url):
        try:
            h = dict(self.headers)
            h["Cache-Control"] = "no-cache"
            r = self.session.get(url, headers=h, timeout=8, verify=False)
            body = r.content.decode("utf-8", "ignore")
            # 2026-12-06\uff1a\u7ad9\u65b9\u628a <title> \u52a0\u957f\uff0c\u7ad9\u540d\u9996\u6b21\u51fa\u73b0\u5728\u6b63\u6587\u7b2c 4679 \u5b57\u7b26\uff0c
            # \u539f body[:4000] \u5224\u636e\u628a\u6d3b\u57df 873f8.dikclehn.cc \u8bef\u5224\u6210\u6b7b\u57df\u3002
            # \u6539\u4ee5\u7ad9\u65b9\u4e13\u6709\u5bb9\u5668 hg-card-grid + \u5361\u7247\u6570\u4e3a\u5f62\u6001\u5224\u636e\uff0c\u7ad9\u540d\u524d\u7a97\u53e3\u653e\u5bbd\u5230 20000\u3002
            return (r.status_code == 200 and "hg-card-grid" in body
                    and body.count("hg-drama-card") >= 5 and "51\u77ed\u5267" in body[:20000])
        except Exception:
            return False

    def _from_publish(self):
        """\u53d1\u5e03\u9875 \u2192 \u8df3\u677f \u2192 Base64 \u89e3\u7801\u9875 \u2192 \u62bd\u56fa\u5b9a\u57df \u2192 \u9010\u4e2a\u9a8c\u9996\u9875\u3002\u62bd 0 \u6761\u7b97\u5931\u8d25\uff0c\u4e0d\u4f2a\u9020\u3002"""
        try:
            r = self.session.get(PUBLISH, headers=self.headers, timeout=10, verify=False)
            m = re.search(r'<a[^>]+href=["\'](https?://[^"\']+)', r.text, re.I)
            if not m:
                return ""
            jump_url = m.group(1)
            jump = self.session.get(jump_url, headers=self.headers, timeout=10, verify=False).text
            jump_host = urllib.parse.urlparse(jump_url).netloc.lower()
            # 2026-12-06\uff1a\u53d1\u5e03\u9875\u8df3\u677f\u5df2\u6362\u6210 JSON \u914d\u7f6e\u63a5\u53e3 /redirect/config
            # \uff08data \u91cc\u7684 app_url / domain / backup_domain / main / permanent \u7b49\uff09\uff0c
            # \u65e7\u7684 Base64.decode \u9875\u9762\u5f62\u6001\u8fd8\u5728\uff0c\u4f46\u5df2\u4e0d\u518d\u51fa\u73b0\u5728\u73b0\u884c\u8df3\u677f\u4e0a\u3002
            try:
                cfg = self.session.get("https://" + jump_host + "/redirect/config",
                                       headers=self.headers, timeout=10, verify=False).json()
                urls = []
                def _collect(o):
                    if isinstance(o, str):
                        if o.startswith("http") and not re.search(
                                r'(t\.me|x\.com|twitter|facebook|zydjznect|jsdelivr|google)', o, re.I):
                            u = o if o.endswith("/") else o + "/"
                            if u not in urls:
                                urls.append(u)
                    elif isinstance(o, dict):
                        for v in o.values():
                            _collect(v)
                    elif isinstance(o, list):
                        for v in o:
                            _collect(v)
                _collect((cfg or {}).get("data") or {})
                print("[51\u77ed\u5267] \u53d1\u5e03\u914d\u7f6e\u62bd\u5230 %d \u4e2a\u5019\u9009\u57df" % len(urls))
                for u in urls[:12]:
                    if self._alive(u):
                        return u
            except Exception as e:
                print("[51\u77ed\u5267] \u53d1\u5e03\u914d\u7f6e\u89e3\u6790\u5931\u8d25: %s" % e)
            m = re.search(r'Base64\.decode\(["\']([^"\']+)["\']\)', jump, re.I)
            if not m:
                return ""
            page = base64.b64decode(m.group(1)).decode("utf-8", "ignore")
            doms = re.findall(r'https?://([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.cc)', page, re.I)
            cand, seen = [], set()
            for d in doms:
                d = d.lower()
                if d in seen or d == jump_host or d.endswith("." + jump_host) or "51dj20" in d:
                    continue
                seen.add(d)
                cand.append("https://" + d + "/")
            print("[51\u77ed\u5267] \u53d1\u5e03\u9875\u62bd\u5230 %d \u4e2a\u5019\u9009\u57df" % len(cand))
            for u in cand[:8]:
                if self._alive(u):
                    return u
        except Exception as e:
            print("[51\u77ed\u5267] \u53d1\u5e03\u9875\u53d6\u57df\u5931\u8d25: %s" % e)
        return ""

    def _resolve_domain(self):
        if _LAST_GOOD[0] and _LAST_GOOD[1] > time.time():
            self.host = _LAST_GOOD[0]
            return
        host = ""
        for u in FALLBACK_HOSTS:
            if self._alive(u):
                host = u
                break
        if not host:
            host = self._from_publish()
        if not host:
            host = FALLBACK_HOSTS[0]      # \u5168\u6302\u4e5f\u4e0d\u5199\u6b7b\u7a7a\uff0c\u7559\u7ed9 _req \u62a5\u9519\u4e0e\u4e0b\u6b21\u91cd\u8bd5
            print("[51\u77ed\u5267] \u672a\u53d6\u5230\u6d3b\u57df\uff0c\u6682\u7528\u5185\u7f6e\u9996\u9009")
        self.host = host
        _LAST_GOOD[0], _LAST_GOOD[1] = host, time.time() + _HOST_TTL
        print("[51\u77ed\u5267] \u57df\u540d: %s" % host)

    def _req(self, url):
        try:
            r = self.session.get(url, headers=self.headers, timeout=15, verify=False)
            if r.status_code != 200:
                if _LAST_GOOD[0] and str(url).startswith(_LAST_GOOD[0]):
                    _LAST_GOOD[0], _LAST_GOOD[1] = "", 0.0   # \u6362\u57df\u540e\u522b\u88ab\u9489\u5728 TTL \u91cc
                return ""
            return r.content.decode("utf-8", "ignore")
        except Exception as e:
            print("[51\u77ed\u5267] \u8bf7\u6c42\u5931\u8d25: %s %s" % (url, e))
            return ""

    # ---------- \u901a\u7528\u89e3\u6790 ----------
    def _fix(self, u):
        u = str(u or "").replace("\\u002F", "/").replace("\\/", "/")
        if u.startswith("http"):
            return u
        return self.host.rstrip("/") + "/" + u.lstrip("/")

    def _cover(self, link):
        """\u5c01\u9762\u53d6\u660e\u6587\u5206\u4eab\u56fe\uff1a/{host}share/video/{id}/cover\uff08\u8be6\u89c1\u6587\u4ef6\u5934\u300c\u5c01\u9762\u300d\u6bb5\uff09\u3002
        \u56fe\u5e8a pic.mmgbaa.cn \u662f AES \u5bc6\u6587\uff0c\u58f3\u5b50\u89e3\u4e0d\u51fa\uff1b\u672c\u63a5\u53e3\u662f\u7ad9\u65b9\u81ea\u5df1\u7ed9 OG \u6293\u53d6\u7684\u660e\u6587\u51fa\u53e3\u3002"""
        sid = self._sid(link)
        if not sid:
            return ""
        return self.host.rstrip("/") + "/share/video/" + sid + "/cover"

    def _initial(self, html):
        m = re.search(r'<script[^>]*id=["\']videoInitialData["\'][^>]*>(.*?)</script>', html or "", re.S | re.I)
        if not m:
            return {}
        try:
            return json.loads(m.group(1).strip()) or {}
        except Exception:
            return {}

    def _card_vod(self, block):
        """block = \u4e00\u4e2a .hg-drama-card \u7684 HTML \u7247\u6bb5\uff08\u6b63\u5219\u5207\u5757\uff09\u3002"""
        title = ""
        m = re.search(r'class="hg-drama-card__title"[^>]*>\s*<a[^>]*>(.*?)</a>',
                      block, re.S)
        if m:
            title = _txt(m.group(1))
        link = ""
        m = re.search(r'class="hg-drama-card__cover-link"[^>]*>', block)
        if m:
            link = _attr(m.group(0), "href")
        if not link:
            m = re.search(r'class="hg-drama-card__title"[^>]*>\s*<a[^>]*href="([^"]+)"', block)
            link = m.group(1) if m else ""
        if not title or not link or "/video/" not in link:
            return None
        ep = ""
        m = re.search(r'class="hg-drama-card__episode"[^>]*>(.*?)</span>', block, re.S)
        if m:
            ep = _txt(m.group(1))
        em = re.search("(\u5168\\d+\u96c6|\u66f4\u65b0\u81f3\\d+\u96c6)", ep)
        return {
            "vod_id": self._fix(link),
            "vod_name": title,
            # \u9875\u9762 <img data-src> \u662f AES \u5bc6\u6587\u56fe\u5e8a\uff0c\u6539\u8d70\u660e\u6587\u5206\u4eab\u5c01\u9762
            "vod_pic": self._cover(link),
            "vod_remarks": em.group(1) if em else "",
            "vod_tag": "",
        }

    def _cards(self, html):
        if not html:
            return []
        out, seen = [], set()
        # \u53ea\u53d6 .hg-card-grid \u5bb9\u5668\u5185\u7684\u5361\u7247\uff0c\u6392\u9664\u4fa7\u680f/\u641c\u7d22\u5efa\u8bae\u91cc\u7684\u540c\u540d\u5361\u7247
        grid = html
        gm = re.search(r'class="[^"]*hg-card-grid[^"]*"[^>]*>(.*)', html, re.S)
        if gm:
            grid = gm.group(1)
        for block in re.split(r'<div class="hg-drama-card"', grid)[1:]:
            v = self._card_vod(block)
            if v and v["vod_id"] not in seen:
                seen.add(v["vod_id"])
                out.append(v)
        return out

    def _ranks(self, html):
        if not html:
            return []
        out, seen = [], set()
        for it in re.split(r'<div class="hg-rank-item"', html)[1:]:
            head = it[:400]
            rank = _attr(head, "data-rank") or "?"
            link = ""
            m = re.search(r'class="hg-rank-item__cover"[^>]*>', it)
            if m:
                link = _attr(m.group(0), "href")
            if not link:
                m = re.search(r'class="hg-rank-item__title"[^>]*>\s*<a[^>]*href="([^"]+)"', it)
                link = m.group(1) if m else ""
            title = ""
            m = re.search(r'class="hg-rank-item__title"[^>]*>\s*<a[^>]*>(.*?)</a>', it, re.S)
            if m:
                title = _txt(m.group(1))
            if not title:
                title = _attr(head, "data-track-title")
            if not title or "/video/" not in link:
                continue
            v = {"vod_id": self._fix(link), "vod_name": title,
                 "vod_pic": self._cover(link),
                 "vod_remarks": "\u699c%s" % rank, "vod_tag": ""}
            if v["vod_id"] not in seen:
                seen.add(v["vod_id"])
                out.append(v)
        return out

    def _pager(self, html, pg, count):
        """\u4ece\u5206\u9875\u6761\u6293\u6700\u5927\u9875\u7801\uff1b\u6ca1\u6709\u5206\u9875\u6761\u5c31\u6309\u672c\u9875\u6761\u6570\u4f30\u3002"""
        top = pg
        m = re.search(r'class="[^"]*hg-pager[^"]*"[^>]*data-pages="(\d+)"', html or "")
        if m:
            top = max(top, int(m.group(1)))
        for href in re.findall(r'<a[^>]+href="([^"]+)"[^>]*class="[^"]*hg-pager', html or ""):
            mm = re.search(r"/(\d+)/?$", href)
            if mm:
                top = max(top, int(mm.group(1)))
        if top == pg and count >= 20:
            top = pg + 1
        return top

    def _empty(self, pg):
        return {"list": [], "page": pg, "pagecount": pg, "limit": 20, "total": 0}

    # ---------- \u5165\u53e3 ----------
    def homeContent(self, filter):
        return {"class": CLASSES, "filters": {}, "list": self._cards(self._req(self.host))}

    def homeVideoContent(self):
        return self._cards(self._req(self.host))

    def _url(self, cid, pg):
        cid = str(cid)
        if cid in CAT_PATH:
            base = self.host + CAT_PATH[cid] + "/"
            if cid == "rank_hot":
                return base
            return base if pg <= 1 else base + str(pg) + "/"
        if cid.startswith("tag_"):
            slug = cid[4:]
            base = self.host + "tag/" + slug + "/"
            return base if pg <= 1 else base + "page/" + str(pg) + "/"
        # \u517c\u5bb9\u65e7\u7f13\u5b58\u91cc\u7684\u5206\u7c7b id
        if cid in ("drama", "drama_week", "drama_month", "aisd"):
            return self._url("recommend", pg)
        return self.host

    def categoryContent(self, cid, pg, filter, ext):
        try:
            pg = int(pg) if str(pg).isdigit() else 1
            pg = max(1, pg)
            html = self._req(self._url(cid, pg))
            # \u7ad9\u65b9\u5bf9\u4e0d\u5b58\u5728\u7684\u680f\u76ee/slug \u4f1a\u8fd4\u56de 200 \u7684\u9519\u9875\uff0c\u9875\u91cc\u8fd8\u585e 8 \u5f20\u300c\u63a8\u8350\u300d\u5361\u2014\u2014
            # \u4e0d\u5148\u5224\u9519\u9875\u5c31\u4f1a\u628a\u4e0d\u76f8\u5e72\u5185\u5bb9\u5f53\u6210\u8be5\u5206\u7c7b\u7ed3\u679c\uff082026-11-25 tag_lunli \u4e8b\u6545\uff09\u3002
            head = (html or "")[:8000]
            if not html or "\u9875\u9762\u672a\u627e\u5230" in head or "\u8bbf\u95ee\u7684\u9875\u9762\u51fa\u9519\u4e86" in head:
                return self._empty(pg)
            vods = self._ranks(html) if str(cid) == "rank_hot" else self._cards(html)
            if not vods:
                return self._empty(pg)
            pagecount = 1 if str(cid) == "rank_hot" else self._pager(html, pg, len(vods))
            print("[51\u77ed\u5267] \u5206\u7c7b %s \u7b2c%d\u9875: %d \u6761 / \u5171%d\u9875" % (cid, pg, len(vods), pagecount))
            return {"list": vods, "page": pg, "pagecount": pagecount,
                    "limit": 20, "total": pagecount * 20}
        except Exception as e:
            print("[51\u77ed\u5267] \u5206\u7c7b\u5931\u8d25: %s" % e)
            return self._empty(1)

    def _sid(self, vid):
        s = str(vid or "")
        m = re.search(r"/video/(\d+)", s) or re.search(r"[?&](?:id|video_id)=(\d+)", s)
        if m:
            return m.group(1)
        m = re.search(r"/(?:drama-detail|drama-play|play|actor-detail)/(\d+)", s)
        if m:
            return m.group(1)
        m = re.search(r"(\d+)", s)
        return m.group(1) if m else ""

    def _ep_url(self, sid, ep):
        return self.host + "video/" + str(sid) + "/" + (("ep-" + str(ep) + "/") if ep > 1 else "")

    def detailContent(self, ids):
        try:
            sid = self._sid(ids[0])
            if not sid:
                return {"list": []}
            html = self._req(self._ep_url(sid, 1))
            d = self._initial(html)
            if not d:
                return {"list": []}
            title = str(d.get("title") or "")
            pic = self._cover(sid)        # \u4e0d\u7528 initialData.coverSrc\uff1a\u90a3\u662f\u5bc6\u6587\u56fe\u5e8a
            desc = str(d.get("description") or "")
            tags = [str(x) for x in (d.get("tags") or [])]
            tr = d.get("tracking") or {}
            try:
                total = int(tr.get("total_episode") or 0)
            except Exception:
                total = 0
            total = max(total, int(d.get("ep") or 1), 1)
            srcs = d.get("epPlaySrcs") or {}
            now = time.time()
            slot = _EP_CACHE.setdefault(sid, {})
            for k, v in srcs.items():
                if v:
                    slot[str(k)] = (now, str(v).replace("\\u0026", "&"))
            eps = ["\u7b2c%d\u96c6$%s" % (n, self._ep_url(sid, n)) for n in range(1, total + 1)]
            return {"list": [{
                "vod_id": self._ep_url(sid, 1),
                "vod_name": title,
                "vod_pic": pic,
                "vod_content": desc,
                "vod_remarks": "\u5168%d\u96c6" % total,
                "vod_year": str(d.get("time") or "")[:4],
                "vod_tag": ",".join(tags),
                "vod_play_from": "51\u77ed\u5267",
                "vod_play_url": "#".join(eps),
            }]}
        except Exception as e:
            print("[51\u77ed\u5267] \u8be6\u60c5\u5931\u8d25: %s" % e)
            return {"list": []}

    def searchContent(self, key, quick, pg="1"):
        try:
            pg = max(1, int(pg) if str(pg).isdigit() else 1)
            kw = str(key or "").strip()
            if not kw:
                return self._empty(pg)
            u = self.host + "search/keyword/" + urllib.parse.quote(kw) + "/"
            if pg > 1:
                u += str(pg) + "/"
            html = self._req(u)
            if not html:
                return self._empty(pg)
            # \u65e0\u547d\u4e2d\u9875\u585e\u7684\u662f\u300c\u731c\u4f60\u559c\u6b22\u300d\u5361\uff0c\u5fc5\u987b\u7528\u547d\u4e2d\u6570\u5224\u7a7a\uff0c\u5426\u5219\u641c\u5783\u573e\u8bcd\u4f1a\u51fa\u4e00\u5806\u4e0d\u76f8\u5e72\u6761\u76ee
            # 2026-12-07: \u7ad9\u65b9\u547d\u4e2d\u6570\u6539\u5230 data-track-search-total \u5c5e\u6027\uff1b\u6587\u6848\u515c\u5e95
            total = 0
            m = re.search(r'data-track-search-total="(\d+)"', html)
            if m:
                total = int(m.group(1))
            else:
                m = re.search("\u5171\\s*(\\d+)\\s*\u4e2a\u7ed3\u679c", _txt(html))
                if m:
                    total = int(m.group(1))
            if total <= 0:
                return self._empty(pg)
            vods = self._cards(html)
            pagecount = self._pager(html, pg, len(vods))
            print("[51\u77ed\u5267] \u641c\u7d22 %s \u7b2c%d\u9875: %d \u6761 / \u547d\u4e2d%d / \u5171%d\u9875" % (kw, pg, len(vods), total, pagecount))
            return {"list": vods, "page": pg, "pagecount": pagecount,
                    "limit": 20, "total": total}
        except Exception as e:
            print("[51\u77ed\u5267] \u641c\u7d22\u5931\u8d25: %s" % e)
            return self._empty(1)

    def isVideoFormat(self, url):
        return bool(re.search(r"\.(m3u8|mp4|m4v|ts)(\?|$)", str(url), re.I))

    def _play_api(self, sid, ep):
        """2026-12-06\uff1a\u7ad9\u65b9\u628a\u76f4\u94fe\u4ece SSR \u632a\u5230 /api/videos/:id/play?ep=N&page_texts=0\u3002
        \u8fd4\u56de data.video_url\uff08m3u8\uff0c\u5e26 auth_key \u65f6\u6548\u7968\u636e\uff09\uff1b\u9875\u9762 videoSrc \u5df2\u6052\u7a7a\u3002"""
        try:
            u = (self.host.rstrip("/") + "/api/videos/" + urllib.parse.quote(str(sid))
                 + "/play?ep=%d&page_texts=0" % int(ep))
            r = self.session.get(u, headers=self.headers, timeout=12, verify=False)
            if r.status_code != 200:
                return ""
            d = (r.json() or {}).get("data") or {}
            src = str(d.get("video_url") or "")
            if src and not src.startswith("http"):
                src = self._fix(src)
            return src.replace("\\u0026", "&")
        except Exception as e:
            print("[51\u77ed\u5267] \u64ad\u653e\u63a5\u53e3\u5931\u8d25: %s" % e)
            return ""

    def playerContent(self, flag, id, vipFlags):
        url = str(id or "").replace("\\u002F", "/").replace("\\/", "/")
        ret = {"parse": 0, "url": url, "header": json.dumps(self.headers, ensure_ascii=False)}
        try:
            if self.isVideoFormat(url):
                return ret
            sid, ep = self._sid(url), 0
            m = re.search(r"/video/\d+/ep-(\d+)", url)
            if m:
                ep = int(m.group(1))
            else:
                m = re.search(r"/play/\d+/(\d+)", url)     # \u65e7\u7248\u96c6\u9875 URL \u517c\u5bb9
                if m:
                    ep = int(m.group(1))
                elif "drama-play" in url or "episode_id=" in url:
                    # \u65e7\u7248 episode_id \u4e0e\u65b0\u7248\u96c6\u5e8f\u53f7\u662f\u4e24\u5957 id\uff0c\u65e0\u6cd5\u6620\u5c04 \u21d2 \u4e0d\u731c\u3001\u4e0d\u4e32\u96c6
                    print("[51\u77ed\u5267] \u65e7\u7248\u96c6\u5730\u5740\u65e0\u6cd5\u6620\u5c04\uff0c\u8fd4\u56de\u539f\u5730\u5740\uff0c\u8bf7\u91cd\u65b0\u4ece\u8be6\u60c5\u70b9\u9009")
                    return ret
                else:
                    ep = 1
            if not sid:
                return ret
            src = ""
            slot = _EP_CACHE.get(sid) or {}
            hit = slot.get(str(ep))
            if hit and time.time() - hit[0] < _EP_TTL:
                src = hit[1]
            now = time.time()
            if not src:
                src = self._play_api(sid, ep)
            if not src:
                # SSR \u65e7\u5f62\u6001\u515c\u5e95\uff08\u5f53\u524d\u9875\u9762 videoSrc \u6052\u7a7a\uff0c\u7559\u7740\u9632\u7ad9\u65b9\u56de\u9000\uff09
                d = self._initial(self._req(self._ep_url(sid, ep)))
                src = str(d.get("videoSrc") or (d.get("epPlaySrcs") or {}).get(str(ep)) or "")
                src = src.replace("\\u0026", "&")
                for k, v in (d.get("epPlaySrcs") or {}).items():
                    if v:
                        slot[str(k)] = (now, str(v).replace("\\u0026", "&"))
            if src:
                slot[str(ep)] = (now, src)
            _EP_CACHE[sid] = slot
            if not src:
                print("[51\u77ed\u5267] %s \u7b2c%d\u96c6\u65e0\u76f4\u94fe\uff0c\u4e0d\u505a\u515c\u5e95\u4e32\u96c6" % (sid, ep))
                return ret
            ret["url"] = src
            return ret
        except Exception as e:
            print("[51\u77ed\u5267] \u64ad\u653e\u89e3\u6790\u5931\u8d25: %s" % e)
            return ret

    def localProxy(self, param):
        # \u65b0\u7248\u5c01\u9762\u662f\u666e\u901a\u56fe\u5e8a\u76f4\u94fe\u3001\u65e0\u52a0\u5bc6\uff1b\u5f39\u5e55\u63a5\u53e3\u5df2\u968f\u65e7\u7248\u4e00\u8d77\u4e0b\u7ebf
        return [404, "text/plain", "", {}]

    def destroy(self):
        try:
            self.session.close()
        except Exception:
            pass
