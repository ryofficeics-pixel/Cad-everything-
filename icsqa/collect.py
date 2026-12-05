"""CAD Parser: read a DXF (never modified) and collect what the checks need, in printed (paper mm) terms."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import ezdxf
from ezdxf.math import Vec2

from icsqa.core import VP, text_box, viewports


@dataclass
class PText:
    text: str
    h: float                     # printed height mm
    box: tuple                   # paper mm box
    layout: str
    handle: str
    kind: str                    # text | mtext | dim | attrib
    space: str                   # paper | model
    xy: tuple                    # native coordinate (model or paper)
    width_factor: float = 1.0
    style: str = "Standard"


@dataclass
class Drawing:
    path: Path
    doc: object
    vps: list[VP]
    layouts: list                                  # paper-space layouts (excluding Model)
    texts: list[PText] = field(default_factory=list)
    model_text_unseen: list = field(default_factory=list)
    audit: object = None


def load(path) -> Drawing:
    path = Path(path)
    if path.suffix.lower() == ".dwg":
        raise RuntimeError("DWG input needs conversion to DXF first (ODA/LibreDWG); not available -> NOT_CHECKED")
    try:
        doc = ezdxf.readfile(path)
        aud = doc.audit()
    except ezdxf.DXFStructureError:
        from ezdxf import recover
        doc, aud = recover.readfile(path)
    return from_doc(doc, path, aud)


def from_doc(doc, path=None, aud=None) -> Drawing:
    """Drawing view of an in-memory document (generator use; the document is not audited or changed)."""
    lays = [lay for lay in doc.layouts if lay.name != "Model"]
    d = Drawing(Path(path or "<memory>"), doc, viewports(doc), lays, audit=aud)
    _collect_texts(d)
    return d


def _plain(e) -> tuple[str, float, float, str, float]:
    """(text, height, width_factor, align, rot) for TEXT/ATTRIB/MTEXT."""
    t = e.dxftype()
    if t in ("TEXT", "ATTRIB"):
        al, _, _ = e.get_placement()
        return e.dxf.text, e.dxf.height, e.dxf.get("width", 1.0), al.name, e.dxf.get("rotation", 0.0)
    txt = e.plain_text().replace("\n", " | ")
    ap = e.dxf.get("attachment_point", 1)
    v = {1: "TOP", 2: "TOP", 3: "TOP", 4: "MIDDLE", 5: "MIDDLE", 6: "MIDDLE"}.get(ap, "BOTTOM")
    hz = {1: "LEFT", 4: "LEFT", 7: "LEFT", 2: "CENTER", 5: "CENTER", 8: "CENTER"}.get(ap, "RIGHT")
    return txt, e.dxf.char_height, 1.0, f"{v}_{hz}", e.dxf.get("rotation", 0.0)


def _ins(e) -> Vec2:
    t = e.dxftype()
    if t in ("TEXT", "ATTRIB"):
        return Vec2(e.get_placement()[1])
    return Vec2(e.dxf.insert)


def _text_entities(space):
    """TEXT/MTEXT/ATTRIB plus text inside INSERTs (depth 1) and dimension text (virtual MTEXT)."""
    for e in space:
        t = e.dxftype()
        if t in ("TEXT", "MTEXT"):
            yield e, e, t.lower()
        elif t == "INSERT":
            for a in e.attribs:
                yield a, e, "attrib"
            try:
                for v in e.virtual_entities():
                    if v.dxftype() in ("TEXT", "MTEXT"):
                        yield v, e, "text"
            except Exception:  # noqa: BLE001 - broken block refs are reported by PAR-005
                pass
        elif t == "DIMENSION":
            try:
                for v in e.virtual_entities():
                    if v.dxftype() == "MTEXT":
                        yield v, e, "dim"
            except Exception:  # noqa: BLE001
                pass


def _collect_texts(d: Drawing):
    for ps in d.layouts:
        for e, owner, kind in _text_entities(ps):
            txt, h, wf, al, rot = _plain(e)
            if not txt.strip():
                continue
            p = _ins(e)
            d.texts.append(PText(txt, h, text_box(txt, h, p.x, p.y, al, rot), ps.name, owner.dxf.handle, kind,
                                 "paper", (p.x, p.y), wf, e.dxf.get("style", "Standard")))
    by_layout: dict[str, list[VP]] = {}
    for v in d.vps:
        by_layout.setdefault(v.layout, []).append(v)
    for e, owner, kind in _text_entities(d.doc.modelspace()):
        txt, h, wf, al, rot = _plain(e)
        if not txt.strip():
            continue
        p = _ins(e)
        seen = False
        for v in d.vps:
            if v.contains(p.x, p.y) and e.dxf.layer not in v.frozen:
                seen = True
                s = v.scale
                pp = v.to_paper(p.x, p.y)
                d.texts.append(PText(txt, h * s, text_box(txt, h * s, pp[0], pp[1], al, rot), v.layout,
                                     owner.dxf.handle, kind, "model", (p.x, p.y), wf, e.dxf.get("style", "Standard")))
        if not seen:
            d.model_text_unseen.append((owner.dxf.handle, txt, (p.x, p.y)))


def layout_texts(d: Drawing, name: str, space: str | None = "paper") -> list[PText]:
    return [t for t in d.texts if t.layout == name and (space is None or t.space == space)]
