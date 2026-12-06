"""Shared types for the ICS CAD anti-slop engine: findings, check records, rule config, sheet geometry.

Anti-slop contract (enforced here, not only documented):
- A check is recorded with status PASS / FAIL / NOT_CHECKED / MANUAL_REVIEW. A check that did not run is NOT_CHECKED,
  never PASS.
- Every Finding carries severity, location, message and evidence; findings without evidence are rejected.
- Findings are tagged drafting vs engineering and by method (deterministic / visual / ai / human).
"""
from __future__ import annotations

import hashlib
import math
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Iterable

import yaml

HERE = Path(__file__).resolve().parent
SEVERITIES = ("CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO")
SEV_WEIGHT = {"CRITICAL": 25, "HIGH": 10, "MEDIUM": 3, "LOW": 1, "INFO": 0}
STATUSES = ("PASS", "FAIL", "NOT_CHECKED", "MANUAL_REVIEW")
GATES = ("mandatory", "tolerated", "informational")


@dataclass
class Finding:
    rule: str
    severity: str
    message: str
    evidence: str
    layout: str = "Model"              # layout / sheet name
    handle: str | None = None          # DXF entity handle
    xy: tuple[float, float] | None = None       # model or paper coordinate (see space)
    space: str = "model"               # model | paper | pdf
    bbox: tuple[float, float, float, float] | None = None  # paper mm box for visual evidence
    category: str = "drafting"         # drafting | engineering
    method: str = "deterministic"      # deterministic | visual | ai | human
    fix: str = ""
    layer: str | None = None           # entity layer (geometry/layer findings)
    tolerance: float | None = None     # tolerance the finding was judged against (mm)
    confidence: str | None = None      # high | medium | low: how sure the engine is that this is a real defect
    classification: str | None = None  # e.g. probable_defect | likely_intentional | needs_review

    def __post_init__(self):
        if self.severity not in SEVERITIES:
            raise ValueError(f"bad severity {self.severity}")
        if not self.evidence:
            raise ValueError(f"finding {self.rule} has no evidence")
        if self.xy is not None and hasattr(self.xy, "x"):
            self.xy = (self.xy.x, self.xy.y)
        if self.xy is not None:
            self.xy = (round(float(self.xy[0]), 1), round(float(self.xy[1]), 1))
        if self.bbox is not None:
            self.bbox = tuple(round(float(v), 2) for v in self.bbox)

    def location(self) -> str:
        parts = [self.layout]
        if self.handle:
            parts.append(f"#{self.handle}")
        if self.xy:
            parts.append(f"{self.space}({self.xy[0]}, {self.xy[1]})")
        return " ".join(parts)

    def as_dict(self):
        return asdict(self)


@dataclass
class Check:
    rule: str
    title: str
    module: str
    method: str
    status: str = "NOT_CHECKED"
    note: str = ""
    findings: list[Finding] = field(default_factory=list)

    def done(self, findings: Iterable[Finding] = (), note: str = ""):
        self.findings = list(findings)
        self.status = "FAIL" if any(f.severity != "INFO" for f in self.findings) else "PASS"
        self.note = note
        return self

    def skip(self, why: str):
        self.status, self.note, self.findings = "NOT_CHECKED", why, []
        return self

    def manual(self, why: str):
        self.status, self.note, self.findings = "MANUAL_REVIEW", why, []
        return self


class Rules:
    """CAD_RULES.yaml + CAD_LAYER_STANDARD.yaml + CAD_DIMENSION_RULES.yaml."""

    def __init__(self, rules=None, layers=None, dims=None):
        self.rules = yaml.safe_load(Path(rules or HERE / "CAD_RULES.yaml").read_text())
        self.layers = yaml.safe_load(Path(layers or HERE / "CAD_LAYER_STANDARD.yaml").read_text())
        self.dims = yaml.safe_load(Path(dims or HERE / "CAD_DIMENSION_RULES.yaml").read_text())
        self.by_id = {r["id"]: r for r in self.rules["rules"]}

    def check(self, rid: str, module: str) -> Check:
        r = self.by_id[rid]
        return Check(rid, r["title"], module, r["method"])

    def sev(self, rid: str) -> str:
        return self.by_id[rid]["severity"]

    def enabled(self, rid: str) -> bool:
        return self.by_id[rid].get("enabled", True)

    def param(self, key, default=None):
        return self.rules.get("params", {}).get(key, default)

    def gate(self, rid: str) -> str:
        """Release-gate class of a rule: mandatory | tolerated | informational.
        Explicit `gate:` in CAD_RULES.yaml wins. Without it, INFO rules are informational and EVERY other rule is
        mandatory (fail-safe: a rule is tolerated only where the catalogue says so explicitly)."""
        r = self.by_id[rid]
        g = r.get("gate") or ("informational" if r["severity"] == "INFO" else "mandatory")
        if g not in GATES:
            raise ValueError(f"{rid}: bad gate class {g}")
        return g

    def cat(self, rid: str) -> str:
        return self.by_id[rid].get("category", "drafting")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ------------------------------------------------------------------ paper <-> model through viewports
@dataclass
class VP:
    handle: str
    layout: str
    cx: float
    cy: float
    w: float
    h: float
    vcx: float
    vcy: float
    vh: float
    frozen: tuple = ()

    @property
    def scale(self) -> float:          # paper mm per model unit
        return self.h / self.vh

    @property
    def denom(self) -> float:          # 1:N
        return self.vh / self.h

    def model_box(self):
        hw, hh = self.w / 2 / self.scale, self.h / 2 / self.scale
        return (self.vcx - hw, self.vcy - hh, self.vcx + hw, self.vcy + hh)

    def paper_box(self):
        return (self.cx - self.w / 2, self.cy - self.h / 2, self.cx + self.w / 2, self.cy + self.h / 2)

    def contains(self, x, y) -> bool:
        x0, y0, x1, y1 = self.model_box()
        return x0 <= x <= x1 and y0 <= y <= y1

    def to_paper(self, x, y):
        s = self.scale
        return (self.cx + (x - self.vcx) * s, self.cy + (y - self.vcy) * s)


def viewports(doc) -> list[VP]:
    out = []
    for ps in doc.layouts:
        if ps.name == "Model":
            continue
        for v in ps.query("VIEWPORT"):
            if v.dxf.status == 1 or v.dxf.height <= 0 or v.dxf.view_height <= 0:
                continue
            fr = tuple(getattr(v, "frozen_layers", ()) or ())
            out.append(VP(v.dxf.handle, ps.name, v.dxf.center.x, v.dxf.center.y, v.dxf.width, v.dxf.height,
                          v.dxf.view_center_point.x, v.dxf.view_center_point.y, v.dxf.view_height, fr))
    return out


def vps_at(vps: list[VP], x: float, y: float) -> list[VP]:
    return [v for v in vps if v.contains(x, y)]


# ------------------------------------------------------------------ text extents
_fonts: dict = {}
_font_ok: bool | None = None


def text_width(text: str, h: float, font: str = "arial.ttf") -> float:
    """Advance width via ezdxf font metrics; falls back to 0.6*h per char (stated in reports)."""
    global _font_ok
    try:
        from ezdxf.fonts import fonts
        f = _fonts.get((font, round(h, 4)))
        if f is None:
            f = _fonts[(font, round(h, 4))] = fonts.make_font(font, h)
        _font_ok = True
        return f.text_width(text)
    except Exception:  # noqa: BLE001
        _font_ok = False
        return 0.6 * h * len(text)


def mtext_size(lines: list[str], h: float, wrap_w: float = 0.0, spacing: float = 1.0, wf: float = 1.0):
    """(width, height) of MTEXT: explicit lines, word-wrapped to the MTEXT column width when one is set,
    line pitch 5/3 * h * spacing factor (AutoCAD default)."""
    rows = []
    for ln in lines or [""]:
        if wrap_w > 0 and text_width(ln, h) * wf > wrap_w:
            cur = ""
            for w in ln.split(" "):
                cand = (cur + " " + w).strip()
                if cur and text_width(cand, h) * wf > wrap_w:
                    rows.append(cur)
                    cur = w
                else:
                    cur = cand
            rows.append(cur)
        else:
            rows.append(ln)
    width = max(text_width(r, h) * wf for r in rows) if rows else 0.0
    n = len(rows)
    return width, h + (n - 1) * h * 5 / 3 * spacing, n


def text_box(text: str, h: float, x: float, y: float, align: str, rot: float, wf: float = 1.0,
             size: tuple | None = None):
    """Paper box of a text. `wf` = width factor; `size` = (width, height) override (MTEXT multi-line)."""
    w = text_width(text, h) * wf
    if size is not None:
        w, h = size
    horiz = align.split("_")[-1]
    ax = {"LEFT": 0.0, "CENTER": 0.5, "MIDDLE": 0.5, "RIGHT": 1.0}.get(horiz, 0.0)
    ay = 0.0 if ("BOTTOM" in align or align in ("LEFT", "CENTER", "RIGHT", "ALIGNED", "FIT")) else (
        1.0 if "TOP" in align else 0.5)
    if align == "MIDDLE":
        ax, ay = 0.5, 0.5
    r = math.radians(rot)
    c, s = math.cos(r), math.sin(r)
    pts = []
    for dx, dy in ((-ax * w, -ay * h), ((1 - ax) * w, -ay * h), ((1 - ax) * w, (1 - ay) * h), (-ax * w, (1 - ay) * h)):
        pts.append((x + dx * c - dy * s, y + dx * s + dy * c))
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return (min(xs), min(ys), max(xs), max(ys))


def box_overlap(a, b, tol=0.0) -> bool:
    return min(a[2], b[2]) - max(a[0], b[0]) > tol and min(a[3], b[3]) - max(a[1], b[1]) > tol


def pairs_overlapping(boxes: list, tol: float):
    """Yield index pairs of overlapping boxes using an STRtree (scales to large drawings)."""
    from shapely import box as sbox
    from shapely.strtree import STRtree
    geoms = [sbox(*b) for b in boxes]
    if not geoms:
        return
    tree = STRtree(geoms)
    a, b = tree.query(geoms, predicate="intersects")
    for i, j in zip(a.tolist(), b.tolist()):
        if i < j and box_overlap(boxes[i], boxes[j], tol):
            yield i, j


def anchor(e):
    """A representative (x, y) of an entity for locating findings, or None."""
    for k in ("insert", "start", "center", "defpoint"):
        if e.dxf.is_supported(k) and e.dxf.hasattr(k):
            v = e.dxf.get(k)
            return (v[0], v[1])
    if e.dxftype() == "LWPOLYLINE" and len(e):
        p = e[0]
        return (p[0], p[1])
    return None
