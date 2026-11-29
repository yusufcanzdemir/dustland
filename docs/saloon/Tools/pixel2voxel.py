#!/usr/bin/env python3
"""
pixel2voxel.py
Yapay zekâ (Gemini vb.) ile üretilmiş "pixel art" görselleri temizler ve
Unity'ye aktarılabilir voxel 3D modellere (.obj + .mtl + palet dokusu) çevirir.

Adımlar:
  clean : arka planı siler, gerçek piksel ızgarasını bulup küçültür,
          renkleri ortak bir palete oturtur, kenarları kırpar.
  voxel : temiz sprite'ı 3D voxel modele çevirir (greedy meshing ile
          az üçgen, mobil dostu). Tüm modeller aynı palet dokusunu
          paylaşabilir -> tek materyal, az draw call.
  all   : clean + voxel art arda.

Gereksinim:  pip install pillow numpy
"""
import argparse
import sys
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image

IMG_EXT = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}

# Vahşi batı için başlangıç paleti (istediğiniz gibi değiştirin)
WESTERN_PALETTE = [
    "1a1220", "3b2a2a", "5c3b28", "7a4e2d", "9c6b3c", "c08a52",  # kontur, ahşap/deri
    "e0b77a", "f2d6a2", "fff4dc",                                # kum, krem, beyaz
    "8a2f2a", "b8453a", "e07a4f",                                # kırmızı tonlar
    "c9932e", "f0c24b", "6b5a2a",                                # viski, altın, hardal
    "2f4a3a", "4f7a4a", "8fae5c",                                # kaktüs yeşilleri
    "2b3f5c", "4a73a8", "8ec3e6",                                # gökyüzü, kot
    "3d3d46", "6e6e78", "a8a8b0",                                # metal, gri
]


# ----------------------------------------------------------------- yardımcılar
def list_images(path):
    p = Path(path)
    if p.is_dir():
        return sorted(f for f in p.iterdir() if f.suffix.lower() in IMG_EXT)
    if p.is_file():
        return [p]
    sys.exit(f"Bulunamadı: {path}")


def hex_to_rgb(h):
    h = h.strip().lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def load_palette(spec):
    """'western', 'auto' ya da .hex dosya yolu (Lospec formatı: satır başına bir renk)."""
    if spec is None or spec == "auto":
        return None
    if spec == "western":
        return np.array([hex_to_rgb(h) for h in WESTERN_PALETTE], dtype=np.uint8)
    lines = [l.strip() for l in Path(spec).read_text().splitlines()]
    cols = [hex_to_rgb(l) for l in lines if l and not l.startswith(";")]
    if not cols:
        sys.exit(f"Palet dosyası boş: {spec}")
    return np.array(cols, dtype=np.uint8)


def save_palette_hex(pal, path):
    Path(path).write_text("\n".join("%02x%02x%02x" % tuple(c) for c in pal) + "\n")


def rgb_to_lab(rgb):
    c = rgb.astype(np.float64) / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    m = np.array([[0.4124, 0.3576, 0.1805],
                  [0.2126, 0.7152, 0.0722],
                  [0.0193, 0.1192, 0.9505]])
    xyz = (c @ m.T) / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16,
                     500 * (f[..., 0] - f[..., 1]),
                     200 * (f[..., 1] - f[..., 2])], axis=-1)


def snap_to_palette(rgb, pal):
    """Her pikseli algısal olarak en yakın palet rengine oturtur (dither yok)."""
    flat = rgb.reshape(-1, 3)
    uniq, inv = np.unique(flat, axis=0, return_inverse=True)
    d = ((rgb_to_lab(uniq)[:, None, :] - rgb_to_lab(pal)[None, :, :]) ** 2).sum(-1)
    idx = d.argmin(1)[inv.ravel()]
    return pal[idx].reshape(rgb.shape), idx.reshape(rgb.shape[:2])


# ------------------------------------------------------- piksel ızgarası bulma
def _grid_scores(profile, max_p):
    total = profile.sum()
    pos = np.arange(1, len(profile) + 1)  # sınır, x ile x+1 arasında
    res = {}
    if total <= 0:
        return res, total
    for p in range(4, max_p + 1):
        bins = np.bincount(pos % p, weights=profile, minlength=p)
        win = bins + np.roll(bins, 1) + np.roll(bins, -1)  # ±1 px tolerans
        s = win.max() / total
        base = 3.0 / p
        res[p] = ((s - base) / (1 - base), int(win.argmax()))
    return res, total


def background_colors(rgb):
    """Kenar piksellerindeki baskın renk(ler). Damalı sahte şeffaflığı da yakalar."""
    border = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]]).astype(np.int32)
    q = border // 16
    keys, counts = np.unique(q, axis=0, return_counts=True)
    bg_keys = keys[counts >= 0.15 * len(border)]
    if len(bg_keys) == 0:
        bg_keys = keys[[counts.argmax()]]
    return [np.median(border[(q == k).all(1)], axis=0) for k in bg_keys]


def near_background(rgb, tol):
    near = np.zeros(rgb.shape[:2], bool)
    for c in background_colors(rgb):
        near |= np.abs(rgb.astype(np.int32) - c).max(-1) <= tol
    return near


def edge_profiles(arr, ignore=None, thresh=32):
    a = arr.astype(np.int32)
    dx = np.abs(a[:, 1:] - a[:, :-1]).max(-1) > thresh
    dy = np.abs(a[1:] - a[:-1]).max(-1) > thresh
    if ignore is not None:  # iki tarafı da arka plan olan kenarları sayma
        dx &= ~(ignore[:, 1:] & ignore[:, :-1])
        dy &= ~(ignore[1:] & ignore[:-1])
    return dx.sum(0).astype(float), dy.sum(1).astype(float)


def detect_grid(arr, ignore=None, fixed_p=None):
    """AI çizimindeki 'büyük pikseller'in boyutunu (p) ve ofsetini tahmin eder."""
    h, w = arr.shape[:2]
    px, py = edge_profiles(arr, ignore)
    max_p = fixed_p or max(4, min(64, min(w, h) // 8))
    sx, tx = _grid_scores(px, max_p)
    sy, ty = _grid_scores(py, max_p)
    if not sx or not sy:
        return None
    comb = {p: (sx[p][0] * tx + sy[p][0] * ty) / (tx + ty) for p in sx}
    if fixed_p:
        return fixed_p, sx[fixed_p][1] % fixed_p, sy[fixed_p][1] % fixed_p, comb[fixed_p]
    best = max(comb.values())
    if best < 0.35:
        return None
    p = max(q for q, v in comb.items() if v >= 0.9 * best)
    return p, sx[p][1] % p, sy[p][1] % p, comb[p]


def downscale_grid(arr, p, ox, oy):
    h, w = arr.shape[:2]
    nw, nh = (w - ox) // p, (h - oy) // p
    blk = arr[oy:oy + nh * p, ox:ox + nw * p].reshape(nh, p, nw, p, arr.shape[2])
    q0, q1 = p // 4, max(p // 4 + 1, (3 * p) // 4)
    core = blk[:, q0:q1, :, q0:q1]  # blok merkezinden örnekle (kenar karışmasını önler)
    return np.median(core, axis=(1, 3)).astype(np.uint8)


# ------------------------------------------------------------ arka plan silme
def remove_background(rgba, tol):
    """Kenarlardaki baskın renk(ler)den flood-fill ile arka planı siler.
    Sahte 'şeffaflık' damalı deseni (iki gri) de yakalanır."""
    h, w = rgba.shape[:2]
    near = near_background(rgba[..., :3], tol)
    mask = np.zeros((h, w), bool)
    dq = deque()
    for y in range(h):
        for x in (0, w - 1):
            if near[y, x] and not mask[y, x]:
                mask[y, x] = True; dq.append((y, x))
    for x in range(w):
        for y in (0, h - 1):
            if near[y, x] and not mask[y, x]:
                mask[y, x] = True; dq.append((y, x))
    while dq:
        y, x = dq.popleft()
        for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
            if 0 <= ny < h and 0 <= nx < w and near[ny, nx] and not mask[ny, nx]:
                mask[ny, nx] = True; dq.append((ny, nx))
    out = rgba.copy()
    out[mask, 3] = 0
    return out


def crop_to_content(rgba):
    ys, xs = np.nonzero(rgba[..., 3] > 0)
    if len(xs) == 0:
        return rgba
    return rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


# ---------------------------------------------------------------- CLEAN adımı
def reduce_image(path, args):
    img = Image.open(path).convert("RGBA")
    arr = np.array(img)
    has_alpha = (arr[..., 3] < 250).mean() > 0.01

    if args.size:
        s = args.size / max(img.size)
        small = img.resize((max(1, round(img.width * s)), max(1, round(img.height * s))),
                           Image.Resampling.BOX)
        arr = np.array(small)
        info = f"--size {args.size}"
    else:
        ignore = None if has_alpha else near_background(arr[..., :3], args.bg_tol)
        if has_alpha:
            ignore = arr[..., 3] < 128
        fixed = args.scale if args.scale and args.scale >= 4 else None
        if args.scale and args.scale < 4:
            g = (args.scale, 0, 0, 1.0)
        else:
            g = detect_grid(arr, ignore, fixed)
        if g is None:
            s = 32 / max(img.size)
            arr = np.array(img.resize((max(1, round(img.width * s)),
                                       max(1, round(img.height * s))), Image.Resampling.BOX))
            info = "ızgara bulunamadı -> 32 px'e küçültüldü (--size ile ayarlayın)"
        else:
            p, ox, oy, sc = g
            arr = downscale_grid(arr, p, ox, oy)
            info = f"piksel boyutu {p}px, ofset ({ox},{oy}), güven {sc:.2f}"

    if has_alpha:
        arr[..., 3] = np.where(arr[..., 3] >= 128, 255, 0)
    elif not args.keep_bg:
        arr[..., 3] = 255
        arr = remove_background(arr, args.bg_tol)
    else:
        arr[..., 3] = 255
    return arr, info


def build_auto_palette(arrays, n, merge_de=12.0):
    px = np.concatenate([a[a[..., 3] > 0][:, :3] for a in arrays if (a[..., 3] > 0).any()])
    img = Image.fromarray(px.reshape(1, -1, 3), "RGB")
    q = img.quantize(colors=n, method=Image.Quantize.MEDIANCUT)
    qi = np.array(q).ravel()
    full = np.array(q.getpalette()[:3 * 256], dtype=np.uint8).reshape(-1, 3)
    used, counts = np.unique(qi, return_counts=True)
    pal, cnt = full[used].astype(np.float64), counts.astype(np.float64)
    # Algısal olarak çok yakın renkleri (gürültü, JPEG) birleştir
    while len(pal) > 1:
        lab = rgb_to_lab(pal)
        d = np.sqrt(((lab[:, None] - lab[None]) ** 2).sum(-1))
        np.fill_diagonal(d, np.inf)
        i, j = np.unravel_index(d.argmin(), d.shape)
        if d[i, j] > merge_de:
            break
        pal[i] = (pal[i] * cnt[i] + pal[j] * cnt[j]) / (cnt[i] + cnt[j])
        cnt[i] += cnt[j]
        pal, cnt = np.delete(pal, j, 0), np.delete(cnt, j)
    return np.clip(np.round(pal), 0, 255).astype(np.uint8)


def cmd_clean(args, files=None):
    files = files or list_images(args.input)
    out = Path(args.output); out.mkdir(parents=True, exist_ok=True)
    reduced = []
    for f in files:
        arr, info = reduce_image(f, args)
        reduced.append((f, arr))
        print(f"[küçült] {f.name}: {info} -> {arr.shape[1]}x{arr.shape[0]}")

    pal = load_palette(args.palette)
    if pal is None:
        pal = build_auto_palette([a for _, a in reduced], args.colors, args.merge)
        print(f"[palet] tüm görsellerden ortak {len(pal)} renklik palet oluşturuldu")
    save_palette_hex(pal, out / "palet.hex")

    results = []
    for f, arr in reduced:
        rgb, _ = snap_to_palette(arr[..., :3], pal)
        arr = np.dstack([rgb, arr[..., 3]])
        arr[arr[..., 3] == 0, :3] = 0
        arr = crop_to_content(arr)
        dst = out / (f.stem + ".png")
        Image.fromarray(arr, "RGBA").save(dst)
        prev = Image.fromarray(arr, "RGBA").resize(
            (arr.shape[1] * 8, arr.shape[0] * 8), Image.Resampling.NEAREST)
        prev.save(out / (f.stem + "_onizleme.png"))
        print(f"[kaydet] {dst} ({arr.shape[1]}x{arr.shape[0]})")
        results.append(dst)
    return results, pal


# ---------------------------------------------------------------- VOXEL adımı
def distance_inside(mask):
    """Her opak pikselin kenara olan (4-komşu) uzaklığı; kenar = 1."""
    d = np.zeros(mask.shape, np.int32)
    cur = mask.copy(); k = 1
    while cur.any():
        d[cur] = k
        pad = np.pad(cur, 1)
        cur = cur & pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:]
        k += 1
    return d


def greedy_quads(grid):
    """Görünen yüzeyleri aynı renkli büyük dikdörtgenlerde birleştirir."""
    quads = []  # (axis, dir, plane, u0, v0, du, dv, color)
    for a in range(3):
        ua, va = (a + 1) % 3, (a + 2) % 3
        g = np.moveaxis(grid, (a, ua, va), (0, 1, 2))
        n = g.shape[0]
        for d in (1, -1):
            for i in range(n):
                cur = g[i]
                j = i + d
                nb = g[j] if 0 <= j < n else np.zeros_like(cur)
                mask = np.where((cur > 0) & (nb == 0), cur, 0)
                if not mask.any():
                    continue
                U, V = mask.shape
                used = np.zeros_like(mask, bool)
                plane = i + (1 if d > 0 else 0)
                for v in range(V):
                    for u in range(U):
                        c = mask[u, v]
                        if c == 0 or used[u, v]:
                            continue
                        du = 1
                        while u + du < U and mask[u + du, v] == c and not used[u + du, v]:
                            du += 1
                        dv = 1
                        while v + dv < V and (mask[u:u + du, v + dv] == c).all() \
                                and not used[u:u + du, v + dv].any():
                            dv += 1
                        used[u:u + du, v:v + dv] = True
                        quads.append((a, d, plane, u, v, du, dv, int(c)))
    return quads


def cmd_voxel_one(png, out, args, pal=None):
    arr = np.array(Image.open(png).convert("RGBA"))
    opaque = arr[..., 3] > 127
    if not opaque.any():
        print(f"[atla] {png.name}: opak piksel yok"); return
    rgb = arr[..., :3]

    if pal is not None:
        _, idx = snap_to_palette(rgb, pal)
        colors = pal
    else:
        colors, inv = np.unique(rgb[opaque], axis=0, return_inverse=True)
        idx = np.zeros(opaque.shape, np.int64); idx[opaque] = inv.ravel()

    H, W = opaque.shape
    D = max(1, args.depth)
    if args.inflate:
        dist = distance_inside(opaque)
        maxd = max(D, args.max_depth or D * 3)
        if (maxd - D) % 2:
            maxd -= 1
        thick = np.minimum(D + 2 * (dist - 1), maxd)
        Z = maxd
    else:
        thick = np.where(opaque, D, 0)
        Z = D

    grid = np.zeros((W, H, Z), np.int32)  # x=sağ, y=yukarı, z=öne doğru
    for r in range(H):
        for c in range(W):
            if opaque[r, c]:
                t = int(thick[r, c]); z0 = (Z - t) // 2
                grid[c, H - 1 - r, z0:z0 + t] = idx[r, c] + 1

    quads = greedy_quads(grid)
    n = len(colors)
    vs = args.voxel_size
    off = np.array([W / 2.0, 0.0, Z / 2.0])
    normals = {(0, 1): 1, (0, -1): 2, (1, 1): 3, (1, -1): 4, (2, 1): 5, (2, -1): 6}

    name = png.stem
    tex_name = "palet.png" if pal is not None else f"{name}_palet.png"
    lines = [f"# pixel2voxel: {name}", f"mtllib {name}.mtl", f"o {name}"]
    verts, faces = [], []
    for (a, d, plane, u0, v0, du, dv, c) in quads:
        ua, va = (a + 1) % 3, (a + 2) % 3
        corners = [(u0, v0), (u0 + du, v0), (u0 + du, v0 + dv), (u0, v0 + dv)]
        if d < 0:
            corners.reverse()
        base = len(verts)
        for (u, v) in corners:
            p = [0.0, 0.0, 0.0]; p[a] = plane; p[ua] = u; p[va] = v
            verts.append((np.array(p) - off) * vs)
        nrm = normals[(a, d)]
        vt = c  # grid değeri = renk indeksi + 1 = OBJ'nin 1-tabanlı vt indeksi
        i1, i2, i3, i4 = base + 1, base + 2, base + 3, base + 4
        faces.append((i1, i2, i3, vt, nrm))
        faces.append((i1, i3, i4, vt, nrm))

    for v in verts:
        lines.append("v %.5f %.5f %.5f" % tuple(v))
    for k in range(n):
        lines.append("vt %.6f 0.5" % ((k + 0.5) / n))
    lines += ["vn 1 0 0", "vn -1 0 0", "vn 0 1 0", "vn 0 -1 0", "vn 0 0 1", "vn 0 0 -1"]
    lines += ["usemtl palet", "s off"]
    for (i1, i2, i3, t, nm) in faces:
        lines.append(f"f {i1}/{t}/{nm} {i2}/{t}/{nm} {i3}/{t}/{nm}")

    (out / f"{name}.obj").write_text("\n".join(lines) + "\n")
    (out / f"{name}.mtl").write_text(
        f"newmtl palet\nKa 1 1 1\nKd 1 1 1\nKs 0 0 0\nd 1\nillum 1\nmap_Kd {tex_name}\n")
    tex_path = out / tex_name
    if pal is None or not tex_path.exists():
        Image.fromarray(np.asarray(colors, np.uint8).reshape(1, -1, 3), "RGB").save(tex_path)
    print(f"[voxel] {name}: {W}x{H}x{Z} grid, {int((grid > 0).sum())} voxel, "
          f"{len(faces)} üçgen -> {out / (name + '.obj')}")


def cmd_voxel(args, files=None, pal=None):
    files = files or [f for f in list_images(args.input) if not f.stem.endswith("_onizleme")]
    out = Path(args.output); out.mkdir(parents=True, exist_ok=True)
    if pal is None:
        pal = load_palette(args.palette) if args.palette not in (None, "auto") else None
    for f in files:
        cmd_voxel_one(f, out, args, pal)


def cmd_all(args):
    out = Path(args.output)
    clean_args = argparse.Namespace(**vars(args)); clean_args.output = str(out / "sprite")
    files, pal = cmd_clean(clean_args)
    vox_args = argparse.Namespace(**vars(args)); vox_args.output = str(out / "model")
    cmd_voxel(vox_args, files, pal)


# ------------------------------------------------------------------------ CLI
def main():
    ap = argparse.ArgumentParser(description="AI pixel art -> temiz sprite -> voxel 3D (.obj)")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def clean_opts(p):
        p.add_argument("--palette", default="auto",
                       help="'auto' (görsellerden üret), 'western' ya da .hex dosyası")
        p.add_argument("--colors", type=int, default=24, help="auto palet en fazla renk sayısı")
        p.add_argument("--merge", type=float, default=12.0,
                       help="auto palette bu kadar yakın renkleri birleştir (ΔE, 0=kapalı)")
        p.add_argument("--size", type=int, help="ızgara aramadan uzun kenarı N px yap")
        p.add_argument("--scale", type=int, help="AI görselindeki bir 'pikselin' boyutu (px)")
        p.add_argument("--bg-tol", type=int, default=40, help="arka plan renk toleransı")
        p.add_argument("--keep-bg", action="store_true", help="arka planı silme")

    def voxel_opts(p):
        p.add_argument("--depth", type=int, default=4, help="kalınlık (voxel)")
        p.add_argument("--inflate", action="store_true",
                       help="ortası kalın, kenarları ince (yuvarlak görünüm)")
        p.add_argument("--max-depth", type=int, help="--inflate için en fazla kalınlık")
        p.add_argument("--voxel-size", type=float, default=1 / 16,
                       help="bir voxelin Unity birimi (varsayılan 1/16 = 16 voxel 1 metre)")

    p = sub.add_parser("clean", help="görselleri temizle ve palete oturt")
    p.add_argument("input"); p.add_argument("-o", "--output", default="temiz")
    clean_opts(p)

    p = sub.add_parser("voxel", help="temiz sprite'ları voxel modele çevir")
    p.add_argument("input"); p.add_argument("-o", "--output", default="modeller")
    p.add_argument("--palette", default=None,
                   help="ortak palet (.hex ya da 'western'); verilirse tüm modeller "
                        "tek palet dokusunu paylaşır")
    voxel_opts(p)

    p = sub.add_parser("all", help="clean + voxel")
    p.add_argument("input"); p.add_argument("-o", "--output", default="cikti")
    clean_opts(p); voxel_opts(p)

    args = ap.parse_args()
    {"clean": cmd_clean, "voxel": cmd_voxel, "all": cmd_all}[args.cmd](args)


if __name__ == "__main__":
    main()
