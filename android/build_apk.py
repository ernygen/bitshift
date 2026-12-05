#!/usr/bin/env python3
"""Builds Sürpriz Salonu as an Android APK without the Android SDK.

Hand-writes classes.dex (a WebView activity), the binary manifest, a tiny
resources.arsc with the launcher icon, zips with alignment and signs with
APK Signature Scheme v2.

usage: python3 build_apk.py <index.html> <out.apk> <key-dir>
"""
import hashlib, io, os, struct, sys, zipfile, zlib, datetime
from PIL import Image, ImageDraw
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa, padding

PKG = 'com.surpriz.salonu'
ACT = PKG + '.MainActivity'
LABEL = 'Sürpriz Salonu'
VERSION_CODE, VERSION_NAME = 2, '1.1'

def u8(v): return struct.pack('<B', v)
def u16(v): return struct.pack('<H', v)
def u32(v): return struct.pack('<I', v & 0xffffffff)
def uleb(v):
    out = bytearray()
    while True:
        b = v & 0x7f; v >>= 7
        if v: out.append(b | 0x80)
        else: out.append(b); return bytes(out)
def align(b, n=4):
    return b + b'\0' * ((-len(b)) % n)

# ---------------------------------------------------------------- DEX
def build_dex():
    CLS = 'L' + ACT.replace('.', '/') + ';'
    ACTIVITY = 'Landroid/app/Activity;'
    WV, WS, WIN = 'Landroid/webkit/WebView;', 'Landroid/webkit/WebSettings;', 'Landroid/view/Window;'
    STR, VCB = 'Ljava/lang/String;', 'Landroid/webkit/ValueCallback;'
    JS = ("(function(){var o={code:'Escape',key:'Escape',bubbles:true};"
          "window.dispatchEvent(new KeyboardEvent('keydown',o));"
          "setTimeout(function(){window.dispatchEvent(new KeyboardEvent('keyup',o))},60)})()")
    URL = 'file:///android_asset/index.html'
    PJS = 'window.__pause&&window.__pause()'

    def shorty(t):
        return t[0] if t[0] != '[' else 'L'
    # method refs: (class, name, ret, params)
    M = {
        'act_init': (ACTIVITY, '<init>', 'V', ()),
        'act_onCreate': (ACTIVITY, 'onCreate', 'V', ('Landroid/os/Bundle;',)),
        'act_setContentView': (ACTIVITY, 'setContentView', 'V', ('Landroid/view/View;',)),
        'act_getWindow': (ACTIVITY, 'getWindow', WIN, ()),
        'win_addFlags': (WIN, 'addFlags', 'V', ('I',)),
        'wv_init': (WV, '<init>', 'V', ('Landroid/content/Context;',)),
        'wv_getSettings': (WV, 'getSettings', WS, ()),
        'wv_loadUrl': (WV, 'loadUrl', 'V', (STR,)),
        'wv_eval': (WV, 'evaluateJavascript', 'V', (STR, VCB)),
        'ws_js': (WS, 'setJavaScriptEnabled', 'V', ('Z',)),
        'ws_dom': (WS, 'setDomStorageEnabled', 'V', ('Z',)),
        'ws_file': (WS, 'setAllowFileAccess', 'V', ('Z',)),
        'ws_media': (WS, 'setMediaPlaybackRequiresUserGesture', 'V', ('Z',)),
        'my_init': (CLS, '<init>', 'V', ()),
        'my_onCreate': (CLS, 'onCreate', 'V', ('Landroid/os/Bundle;',)),
        'my_onBack': (CLS, 'onBackPressed', 'V', ()),
        'my_onPause': (CLS, 'onPause', 'V', ()),
        'act_onBack': (ACTIVITY, 'onBackPressed', 'V', ()),
        'act_onPause': (ACTIVITY, 'onPause', 'V', ()),
        'wv_getUrl': (WV, 'getUrl', STR, ()),
        'str_endsWith': (STR, 'endsWith', 'Z', (STR,)),
    }
    F = {'w': (CLS, 'w', WV)}

    strings, types, protos = set(), set(), set()
    for c, n, r, ps in M.values():
        types.update([c, r, *ps]); strings.add(n)
        protos.add((r, ps))
    for c, n, t in F.values():
        types.update([c, t]); strings.add(n)
    types.update([CLS, ACTIVITY])
    strings.update(types); strings.update([URL, JS, PJS, '#in'])
    for r, ps in protos:
        strings.add(shorty(r) + ''.join(shorty(p) for p in ps))
    S = sorted(strings, key=lambda s: s.encode('utf-16-be'))
    si = {s: i for i, s in enumerate(S)}
    T = sorted(types, key=lambda t: si[t]); ti = {t: i for i, t in enumerate(T)}
    P = sorted(protos, key=lambda p: (ti[p[0]], [ti[x] for x in p[1]]))
    pi = {p: i for i, p in enumerate(P)}
    FL = sorted(F.values(), key=lambda f: (ti[f[0]], si[f[1]], ti[f[2]])); fi = {f: i for i, f in enumerate(FL)}
    ML = sorted(set(M.values()), key=lambda m: (ti[m[0]], si[m[1]], pi[(m[2], m[3])])); mi = {m: i for i, m in enumerate(ML)}
    def m(k): return mi[M[k]]
    def f(k): return fi[F[k]]

    def invoke(op, regs, midx):
        a = len(regs); rr = list(regs) + [0] * (5 - a)
        return [(a << 12) | (rr[4] << 8) | op, midx, (rr[3] << 12) | (rr[2] << 8) | (rr[1] << 4) | rr[0]]
    def inv_v(regs, k): return invoke(0x6e, regs, m(k))
    def inv_s(regs, k): return invoke(0x6f, regs, m(k))
    def inv_d(regs, k): return invoke(0x70, regs, m(k))
    def mro(a): return [(a << 8) | 0x0c]
    def c4(a, v): return [((v & 0xf) << 12) | (a << 8) | 0x12]
    def c16(a, v): return [(a << 8) | 0x13, v & 0xffff]
    def cstr(a, s): return [(a << 8) | 0x1a, si[s]]
    def newi(a, t): return [(a << 8) | 0x22, ti[t]]
    def iput_o(a, b, fld): return [(b << 12) | (a << 8) | 0x5b, f(fld)]
    def iget_o(a, b, fld): return [(b << 12) | (a << 8) | 0x54, f(fld)]
    RET = [0x000e]

    # onCreate: v0-v3 locals, v4=this, v5=bundle
    on_create = (inv_s([4, 5], 'act_onCreate') + inv_v([4], 'act_getWindow') + mro(0) + c16(1, 128)
                 + inv_v([0, 1], 'win_addFlags') + newi(0, WV) + inv_d([0, 4], 'wv_init')
                 + inv_v([0], 'wv_getSettings') + mro(1) + c4(2, 1)
                 + inv_v([1, 2], 'ws_js') + inv_v([1, 2], 'ws_dom') + inv_v([1, 2], 'ws_file')
                 + c4(3, 0) + inv_v([1, 3], 'ws_media') + iput_o(0, 4, 'w')
                 + inv_v([4, 0], 'act_setContentView') + cstr(1, URL) + inv_v([0, 1], 'wv_loadUrl') + RET)
    # onBackPressed: v0-v2 locals, v3=this
    def ifeqz(a, rel): return [(a << 8) | 0x38, rel & 0xffff]
    def mr(a): return [(a << 8) | 0x0a]
    # if the page reports it is inside a game/sub-screen (#in), send Escape to JS; otherwise leave the app
    head = iget_o(0, 3, 'w') + inv_v([0], 'wv_getUrl') + mro(1)
    mid = cstr(2, '#in') + inv_v([1, 2], 'str_endsWith') + mr(2)
    js = cstr(1, JS) + c4(2, 0) + inv_v([0, 1, 2], 'wv_eval') + RET
    exit_ = inv_s([3], 'act_onBack') + RET
    if1 = len(head); if2 = if1 + 2 + len(mid); ex = if2 + 2 + len(js)
    on_back = head + ifeqz(1, ex - if1) + mid + ifeqz(2, ex - if2) + js + exit_
    # onPause: tell the page to pause the running game
    pz = inv_s([3], 'act_onPause') + iget_o(0, 3, 'w')
    on_pause = pz + ifeqz(0, len(pz) + 2 + 2 + 1 + 3 - len(pz)) + cstr(1, PJS) + c4(2, 0) + inv_v([0, 1, 2], 'wv_eval') + RET
    ctor = inv_d([0], 'act_init') + RET
    codes = {'my_init': (1, 1, 1, ctor), 'my_onCreate': (6, 2, 2, on_create), 'my_onBack': (4, 1, 3, on_back), 'my_onPause': (4, 1, 3, on_pause)}

    # layout
    HDR = 0x70
    off = HDR
    sid_off = off; off += 4 * len(S)
    tid_off = off; off += 4 * len(T)
    pid_off = off; off += 12 * len(P)
    fid_off = off; off += 8 * len(FL)
    mid_off = off; off += 8 * len(ML)
    cdef_off = off; off += 32
    data_off = off
    data = bytearray()
    def here(): return data_off + len(data)
    # code items
    code_offs = {}
    for k, (regs, ins, outs, insns) in codes.items():
        while here() % 4: data.append(0)
        code_offs[k] = here()
        data += u16(regs) + u16(ins) + u16(outs) + u16(0) + u32(0) + u32(len(insns)) + b''.join(u16(x) for x in insns)
    # type lists
    while here() % 4: data.append(0)
    tl_off, tl_start, tl_count = {}, here(), 0
    for p in P:
        if p[1] and p[1] not in tl_off:
            while here() % 4: data.append(0)
            tl_off[p[1]] = here(); tl_count += 1
            data += u32(len(p[1])) + b''.join(u16(ti[x]) for x in p[1])
    # string data
    sd_start = here(); sd_offs = []
    for s in S:
        sd_offs.append(here()); data += uleb(len(s.encode('utf-16-le')) // 2) + s.encode('utf-8') + b'\0'
    # class data
    cd_off = here()
    direct = sorted(['my_init'], key=m); virtual = sorted(['my_onCreate', 'my_onBack', 'my_onPause'], key=m)
    data += uleb(0) + uleb(1) + uleb(len(direct)) + uleb(len(virtual))
    data += uleb(f('w')) + uleb(0x2)
    prev = 0
    for k in direct:
        data += uleb(m(k) - prev) + uleb(0x10001) + uleb(code_offs[k]); prev = m(k)
    prev = 0
    for k in virtual:
        acc = 0x4 if k in ('my_onCreate', 'my_onPause') else 0x1
        data += uleb(m(k) - prev) + uleb(acc) + uleb(code_offs[k]); prev = m(k)
    # map
    while here() % 4: data.append(0)
    map_off = here()
    items = [(0x0000, 1, 0), (0x0001, len(S), sid_off), (0x0002, len(T), tid_off), (0x0003, len(P), pid_off),
             (0x0004, len(FL), fid_off), (0x0005, len(ML), mid_off), (0x0006, 1, cdef_off),
             (0x2001, len(codes), min(code_offs.values()))]
    if tl_count: items.append((0x1001, tl_count, min(tl_off.values())))
    items += [(0x2002, len(S), sd_start), (0x2000, 1, cd_off), (0x1000, 1, map_off)]
    items.sort(key=lambda x: x[2])
    data += u32(len(items)) + b''.join(u16(t) + u16(0) + u32(n) + u32(o) for t, n, o in items)

    ids = bytearray()
    ids += b''.join(u32(o) for o in sd_offs)
    ids += b''.join(u32(si[t]) for t in T)
    for r, ps in P:
        ids += u32(si[shorty(r) + ''.join(shorty(x) for x in ps)]) + u32(ti[r]) + u32(tl_off.get(ps, 0) if ps else 0)
    for c, n, t in FL:
        ids += u16(ti[c]) + u16(ti[t]) + u32(si[n])
    for c, n, r, ps in ML:
        ids += u16(ti[c]) + u16(pi[(r, ps)]) + u32(si[n])
    ids += u32(ti[CLS]) + u32(0x1) + u32(ti[ACTIVITY]) + u32(0) + u32(0xffffffff) + u32(0) + u32(cd_off) + u32(0)
    assert HDR + len(ids) == data_off
    size = data_off + len(data)
    hdr = bytearray(b'dex\n035\0' + b'\0' * 4 + b'\0' * 20)
    hdr += u32(size) + u32(HDR) + u32(0x12345678) + u32(0) + u32(0) + u32(map_off)
    hdr += u32(len(S)) + u32(sid_off) + u32(len(T)) + u32(tid_off) + u32(len(P)) + u32(pid_off)
    hdr += u32(len(FL)) + u32(fid_off) + u32(len(ML)) + u32(mid_off) + u32(1) + u32(cdef_off)
    hdr += u32(len(data)) + u32(data_off)
    dex = bytearray(hdr + ids + data)
    dex[12:32] = hashlib.sha1(dex[32:]).digest()
    dex[8:12] = u32(zlib.adler32(bytes(dex[12:])))
    return bytes(dex)

# ---------------------------------------------------------------- string pool (UTF-8)
def string_pool(strs):
    offs, body = [], bytearray()
    for s in strs:
        b = s.encode('utf-8'); n = len(s)
        offs.append(len(body))
        def ln(v): return bytes([v]) if v < 0x80 else bytes([0x80 | (v >> 8), v & 0xff])
        body += ln(n) + ln(len(b)) + b + b'\0'
    body = align(bytes(body))
    hsz = 28; start = hsz + 4 * len(strs)
    chunk = u16(0x0001) + u16(hsz) + u32(start + len(body)) + u32(len(strs)) + u32(0) + u32(0x100) + u32(start) + u32(0)
    return chunk + b''.join(u32(o) for o in offs) + body

# ---------------------------------------------------------------- binary manifest
ATTR_IDS = {'theme': 0x01010000, 'label': 0x01010001, 'icon': 0x01010002, 'name': 0x01010003,
            'exported': 0x01010010, 'screenOrientation': 0x0101001e, 'configChanges': 0x0101001f,
            'minSdkVersion': 0x0101020c, 'versionCode': 0x0101021b, 'versionName': 0x0101021c,
            'targetSdkVersion': 0x01010270, 'hardwareAccelerated': 0x010102d3}
NS = 'http://schemas.android.com/apk/res/android'
STR_T, INT_T, HEX_T, BOOL_T, REF_T = 0x03, 0x10, 0x11, 0x12, 0x01

def build_manifest(icon_id):
    tree = ('manifest', [(None, 'package', STR_T, PKG), (NS, 'versionCode', INT_T, VERSION_CODE), (NS, 'versionName', STR_T, VERSION_NAME)], [
        ('uses-sdk', [(NS, 'minSdkVersion', INT_T, 24), (NS, 'targetSdkVersion', INT_T, 34)], []),
        ('application', [(NS, 'label', STR_T, LABEL), (NS, 'icon', REF_T, icon_id), (NS, 'hardwareAccelerated', BOOL_T, True)], [
            ('activity', [(NS, 'name', STR_T, ACT), (NS, 'exported', BOOL_T, True), (NS, 'screenOrientation', INT_T, 1),
                          (NS, 'configChanges', HEX_T, 0x4a0), (NS, 'theme', REF_T, 0x01030007)], [
                ('intent-filter', [], [
                    ('action', [(NS, 'name', STR_T, 'android.intent.action.MAIN')], []),
                    ('category', [(NS, 'name', STR_T, 'android.intent.category.LAUNCHER')], [])])])])])
    attr_names = sorted(ATTR_IDS, key=ATTR_IDS.get)
    strs = list(attr_names)
    def add(s):
        if s not in strs: strs.append(s)
    def walk(n):
        tag, attrs, kids = n; add(tag)
        for ns, name, t, v in attrs:
            add(name)
            if t == STR_T: add(v)
        for k in kids: walk(k)
    add('android'); add(NS); walk(tree)
    idx = strs.index
    out = bytearray()
    out += string_pool(strs)
    out += u16(0x0180) + u16(8) + u32(8 + 4 * len(attr_names)) + b''.join(u32(ATTR_IDS[a]) for a in attr_names)
    out += u16(0x0100) + u16(16) + u32(24) + u32(1) + u32(0xffffffff) + u32(idx('android')) + u32(idx(NS))
    line = [1]
    def emit(n):
        tag, attrs, kids = n; line[0] += 1
        attrs = sorted(attrs, key=lambda a: ATTR_IDS.get(a[1], 0))
        body = bytearray()
        for ns, name, t, v in attrs:
            raw = idx(v) if t == STR_T else 0xffffffff
            data = idx(v) if t == STR_T else (0xffffffff if v else 0) if t == BOOL_T else v
            body += u32(idx(ns) if ns else 0xffffffff) + u32(idx(name)) + u32(raw) + u16(8) + u8(0) + u8(t) + u32(data)
        out.extend(u16(0x0102) + u16(16) + u32(36 + len(body)) + u32(line[0]) + u32(0xffffffff)
                   + u32(0xffffffff) + u32(idx(tag)) + u16(20) + u16(20) + u16(len(attrs)) + u16(0) + u16(0) + u16(0) + body)
        for k in kids: emit(k)
        out.extend(u16(0x0103) + u16(16) + u32(24) + u32(line[0]) + u32(0xffffffff) + u32(0xffffffff) + u32(idx(tag)))
    emit(tree)
    out += u16(0x0101) + u16(16) + u32(24) + u32(line[0]) + u32(0xffffffff) + u32(idx('android')) + u32(idx(NS))
    return bytes(u16(0x0003) + u16(8) + u32(8 + len(out)) + out)

# ---------------------------------------------------------------- resources.arsc (one drawable)
ICON_PATH = 'res/drawable-nodpi-v4/icon.png'
def build_arsc():
    gpool = string_pool([ICON_PATH])
    tpool = string_pool(['drawable']); kpool = string_pool(['icon'])
    spec = u16(0x0202) + u16(16) + u32(16 + 4) + u8(1) + u8(0) + u16(0) + u32(1) + u32(0)
    config = bytearray(64); config[0:4] = u32(64); config[14:16] = u16(0xffff); config[24:26] = u16(4)
    entry = u16(8) + u16(0) + u32(0) + u16(8) + u8(0) + u8(STR_T) + u32(0)
    thsz = 20 + 64
    typ = u16(0x0201) + u16(thsz) + u32(thsz + 4 + len(entry)) + u8(1) + u8(0) + u16(0) + u32(1) + u32(thsz + 4) + bytes(config) + u32(0) + entry
    name = PKG.encode('utf-16-le').ljust(256, b'\0')
    phsz = 288
    pkg_body = tpool + kpool + spec + typ
    pkg = u16(0x0200) + u16(phsz) + u32(phsz + len(pkg_body)) + u32(0x7f) + name + u32(phsz) + u32(1) + u32(phsz + len(tpool)) + u32(1) + u32(0) + pkg_body
    body = gpool + pkg
    return u16(0x0002) + u16(12) + u32(12 + len(body)) + u32(1) + body, 0x7f010000

# ---------------------------------------------------------------- icon
def build_icon():
    g = 24; im = Image.new('RGB', (g, g), (199, 240, 216)); d = ImageDraw.Draw(im); fg = (67, 82, 61)
    d.rectangle([4, 9, 19, 12], fill=fg)                     # lid
    d.rectangle([5, 13, 18, 20], outline=fg)                 # box
    d.rectangle([11, 9, 12, 20], fill=fg)                    # ribbon
    d.rectangle([11, 9, 12, 12], fill=(199, 240, 216))
    for x, y in [(8, 5), (9, 5), (7, 6), (10, 6), (8, 7), (9, 7), (10, 7), (14, 5), (15, 5), (13, 6), (16, 6), (13, 7), (14, 7), (15, 7), (11, 8), (12, 8)]:
        im.putpixel((x, y), fg)
    big = im.resize((192, 192), Image.NEAREST)
    b = io.BytesIO(); big.save(b, 'PNG'); return b.getvalue()

# ---------------------------------------------------------------- zip with alignment
def build_zip(entries):
    b = io.BytesIO()
    with zipfile.ZipFile(b, 'w') as z:
        for name, data, store in entries:
            zi = zipfile.ZipInfo(name, date_time=(2026, 12, 5, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_STORED if store else zipfile.ZIP_DEFLATED
            if store:
                data_start = b.tell() + 30 + len(name.encode())
                zi.extra = b'\0' * ((-data_start) % 4)
            z.writestr(zi, data)
    return b.getvalue()

# ---------------------------------------------------------------- APK signature scheme v2
def lp(b): return u32(len(b)) + b
def sign_v2(apk, key, cert_der):
    eocd = apk.rfind(b'PK\x05\x06')
    cd_off = struct.unpack('<I', apk[eocd + 16:eocd + 20])[0]
    sections = [apk[:cd_off], apk[cd_off:eocd], apk[eocd:]]
    chunks = []
    for s in sections:
        for i in range(0, len(s), 1 << 20):
            c = s[i:i + (1 << 20)]
            chunks.append(hashlib.sha256(b'\xa5' + u32(len(c)) + c).digest())
    digest = hashlib.sha256(b'\x5a' + u32(len(chunks)) + b''.join(chunks)).digest()
    ALG = 0x0103
    signed = lp(lp(u32(ALG) + lp(digest))) + lp(lp(cert_der)) + lp(b'')
    sig = key.sign(signed, padding.PKCS1v15(), hashes.SHA256())
    pub = key.public_key().public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    signer = lp(signed) + lp(lp(u32(ALG) + lp(sig))) + lp(pub)
    value = lp(lp(signer))
    pair = struct.pack('<Q', 4 + len(value)) + u32(0x7109871a) + value
    size = len(pair) + 8 + 16
    block = struct.pack('<Q', size) + pair + struct.pack('<Q', size) + b'APK Sig Block 42'
    new_eocd = bytearray(sections[2]); new_eocd[16:20] = u32(cd_off + len(block))
    return sections[0] + block + sections[1] + bytes(new_eocd)

def load_key(kdir):
    os.makedirs(kdir, exist_ok=True)
    kp, cp = os.path.join(kdir, 'key.pem'), os.path.join(kdir, 'cert.der')
    if os.path.exists(kp):
        key = serialization.load_pem_private_key(open(kp, 'rb').read(), None)
        return key, open(cp, 'rb').read()
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, 'Surpriz Salonu')])
    now = datetime.datetime(2026, 1, 1, tzinfo=datetime.timezone.utc)
    cert = (x509.CertificateBuilder().subject_name(name).issuer_name(name).public_key(key.public_key())
            .serial_number(x509.random_serial_number()).not_valid_before(now)
            .not_valid_after(now + datetime.timedelta(days=365 * 30)).sign(key, hashes.SHA256()))
    open(kp, 'wb').write(key.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
    der = cert.public_bytes(serialization.Encoding.DER); open(cp, 'wb').write(der)
    return key, der

def main():
    html, out, kdir = sys.argv[1:4]
    arsc, icon_id = build_arsc()
    entries = [('AndroidManifest.xml', build_manifest(icon_id), False), ('classes.dex', build_dex(), False),
               ('resources.arsc', arsc, True), (ICON_PATH, build_icon(), True),
               ('assets/index.html', open(html, 'rb').read(), False)]
    key, cert = load_key(kdir)
    apk = sign_v2(build_zip(entries), key, cert)
    open(out, 'wb').write(apk)
    print('wrote', out, len(apk), 'bytes')

if __name__ == '__main__':
    main()
