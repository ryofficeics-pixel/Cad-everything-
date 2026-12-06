"""Signed human approvals (HUM-*, CRD-002, dispositions of AI / NOT_CHECKED / MANUAL_REVIEW checks).

An approval counts only if ALL of these hold; otherwise it is rejected with a reason (never silently accepted):
- the signer id exists in the controlled registry `AUTHORIZED_SIGNERS.yaml`, the name matches, the signer is
  not expired, the role is one of the signer's roles AND allowed for that rule by the registry policy, and the
  signer is allowed that rule;
- decision is APPROVED; date is ISO-8601, not in the future, not older than policy max_age_days;
- revision, build_id, dxf_sha256 and pdf_sha256 equal the build under test, and evidence_sha256 equals the
  EVIDENCE_MANIFEST.json of the QA run the signer reviewed (gate --reviewed-evidence, verified to be of this build);
  any change to the DXF, PDF or evidence voids the approval;
- approval_id is present, unique in the file and not listed in the registry's `revoked_approvals`; the signer is
  not `revoked` and `valid_until` has not passed (today, not only at the signing date); `expires`, if set, has
  not passed;
- the scope covers what the rule needs (HUM-004: every sheet, possibly over several records; others: ALL sheets);
- the OpenSSH signature (`ssh-keygen -Y sign -n ics-cad-approval`) over the canonical record verifies against the
  signer's registered public key. Without ssh-keygen nothing can be verified, so nothing is accepted.

Editing approvals.yaml by hand therefore cannot authorise anything: it needs a registered private key.

    python -m icsqa.approvals message rec.yaml            # canonical bytes that are signed
    python -m icsqa.approvals sign rec.yaml ~/.ssh/id_ed25519   # adds `signature:` to the record (signer runs this)
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
REGISTRY = HERE / "AUTHORIZED_SIGNERS.yaml"
NS = "ics-cad-approval"
FIELDS = ("approval_id", "rule", "signer", "name", "role", "decision", "date", "expires", "revision", "build_id",
          "dxf_sha256", "pdf_sha256", "evidence_sha256", "scope")


def message(rec: dict) -> bytes:
    """Canonical bytes of a record (all FIELDS, nothing else, sorted keys)."""
    body = {k: rec.get(k) for k in FIELDS}
    if isinstance(body["scope"], list):
        body["scope"] = sorted(str(s) for s in body["scope"])
    return json.dumps(body, sort_keys=True, separators=(",", ":"), default=str).encode()


def load_registry(path: Path | None = None) -> dict:
    p = Path(path or REGISTRY)
    data = yaml.safe_load(p.read_text()) if p.is_file() else {}
    data = data or {}
    data.setdefault("signers", [])
    data.setdefault("policy", {})
    data.setdefault("revoked_approvals", [])
    return data


def _parse_date(v):
    if isinstance(v, datetime):
        d = v
    else:
        d = datetime.fromisoformat(str(v).replace("Z", "+00:00"))
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def _verify_sig(rec: dict, signer: dict) -> str | None:
    """None if the signature verifies, else the reason."""
    if not shutil.which("ssh-keygen"):
        return "ssh-keygen not available: signature cannot be verified"
    sig = rec.get("signature")
    if not sig or "BEGIN SSH SIGNATURE" not in str(sig):
        return "no OpenSSH signature"
    key = str(signer.get("public_key", "")).strip()
    if not key.startswith(("ssh-ed25519 ", "ssh-rsa ", "ecdsa-")):
        return "signer has no valid public key in the registry"
    with tempfile.TemporaryDirectory() as td:
        allowed, sigf = Path(td) / "allowed", Path(td) / "sig"
        allowed.write_text(f'{signer["id"]} namespaces="{NS}" {key}\n')
        sigf.write_text(str(sig).strip() + "\n")
        r = subprocess.run(["ssh-keygen", "-Y", "verify", "-f", str(allowed), "-I", str(signer["id"]), "-n", NS,
                            "-s", str(sigf)], input=message(rec), capture_output=True, timeout=30)
    return None if r.returncode == 0 else "signature does not verify: " + r.stderr.decode(errors="replace").strip()[:120]


def validate(records: list, ctx: dict, registry: dict, now: datetime | None = None) -> tuple[dict, list]:
    """ctx: revision, build_id, dxf_sha256, sheets. Returns ({rule: [valid records]}, [(record, reason)])."""
    now = now or datetime.now(timezone.utc)
    pol = registry["policy"]
    max_age = int(pol.get("max_age_days", 30))
    roles_for = pol.get("rule_roles", {})
    signers = {str(s.get("id")): s for s in registry["signers"]}
    revoked = {str(r.get("approval_id")): r for r in registry.get("revoked_approvals") or [] if isinstance(r, dict)}
    seen = set()
    ok, bad = {}, []
    for rec in records or []:
        if not isinstance(rec, dict):
            bad.append((rec, "record is not a mapping"))
            continue
        why = None
        rid = str(rec.get("rule", ""))
        s = signers.get(str(rec.get("signer", "")))
        try:
            d = _parse_date(rec.get("date"))
        except Exception:  # noqa: BLE001
            d = None
        aid = str(rec.get("approval_id") or "").strip()
        try:
            exp = _parse_date(rec["expires"]) if rec.get("expires") else None
        except Exception:  # noqa: BLE001
            exp = "bad"
        if not aid:
            why = "approval_id missing"
        elif aid in seen:
            why = f"duplicate approval_id {aid}"
        elif aid in revoked:
            why = f"approval {aid} revoked: {revoked[aid].get('reason', 'no reason given')}"
        elif s is None:
            why = "signer not in AUTHORIZED_SIGNERS registry"
        elif s.get("revoked"):
            why = f"signer revoked ({s.get('revoked_reason', 'no reason given')})"
        elif str(rec.get("name", "")).strip() != str(s.get("name", "")).strip():
            why = "name does not match the registered signer"
        elif rec.get("role") not in (s.get("roles") or []):
            why = "role not held by this signer"
        elif rec.get("role") not in roles_for.get(rid, []):
            why = f"role '{rec.get('role')}' not authorised for {rid} by policy"
        elif not ({"*", rid} & set(s.get("rules") or [])):
            why = f"signer not authorised for {rid}"
        elif str(rec.get("decision", "")).upper() != "APPROVED":
            why = "decision is not APPROVED"
        elif d is None:
            why = "date missing or not ISO-8601"
        elif d > now + timedelta(minutes=5):
            why = "date in the future"
        elif d < now - timedelta(days=max_age):
            why = f"approval older than {max_age} days (expired)"
        elif s.get("valid_until") and (d > _parse_date(s["valid_until"]) or now > _parse_date(s["valid_until"])):
            why = "signer authorisation expired"
        elif exp == "bad":
            why = "expires not ISO-8601"
        elif exp is not None and now > exp:
            why = f"approval expired at {rec['expires']}"
        elif str(rec.get("revision")) != str(ctx.get("revision")):
            why = f"revision {rec.get('revision')} != build revision {ctx.get('revision')}"
        elif not ctx.get("build_id") or rec.get("build_id") != ctx.get("build_id"):
            why = "build_id does not match the build under test"
        elif not ctx.get("dxf_sha256") or rec.get("dxf_sha256") != ctx.get("dxf_sha256"):
            why = "dxf_sha256 does not match the file under test"
        elif not ctx.get("pdf_sha256") or rec.get("pdf_sha256") != ctx.get("pdf_sha256"):
            why = "pdf_sha256 does not match the PDF under test"
        elif not ctx.get("evidence_sha256"):
            why = "reviewed evidence manifest not supplied or not verified (--reviewed-evidence)"
        elif rec.get("evidence_sha256") != ctx.get("evidence_sha256"):
            why = "evidence_sha256 does not match the reviewed evidence manifest"
        elif rec.get("scope") != "ALL" and not (isinstance(rec.get("scope"), list) and rec.get("scope")):
            why = "scope must be ALL or a non-empty list of sheets"
        elif isinstance(rec.get("scope"), list) and set(rec["scope"]) - set(ctx.get("sheets", [])):
            why = "scope names sheets that are not in the set"
        else:
            why = _verify_sig(rec, s)
        if aid:
            seen.add(aid)
        if why:
            bad.append((rec, why))
        else:
            ok.setdefault(rid, []).append(rec)
    return ok, bad


def covers_all(recs: list, sheets: list) -> bool:
    got = set()
    for r in recs:
        if r.get("scope") == "ALL":
            return True
        got |= set(r.get("scope") or [])
    return set(sheets) <= got


def main(argv):
    cmd, rec_path = argv[1], Path(argv[2])
    rec = yaml.safe_load(rec_path.read_text())
    if cmd == "message":
        sys.stdout.buffer.write(message(rec))
        return 0
    if cmd == "sign":
        r = subprocess.run(["ssh-keygen", "-Y", "sign", "-f", argv[3], "-n", NS], input=message(rec),
                           capture_output=True, check=True)
        rec["signature"] = r.stdout.decode()
        rec_path.write_text(yaml.safe_dump(rec, sort_keys=False))
        print(f"signed {rec_path}")
        return 0
    raise SystemExit("usage: python -m icsqa.approvals message|sign REC.yaml [KEY]")


if __name__ == "__main__":
    sys.exit(main(sys.argv))
