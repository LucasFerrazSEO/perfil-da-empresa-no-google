"""Build and validate the list of Google Business Profile field limits.

Reads data/campos.json (the only source of truth) and:

- validates every field (unique id, required fields, texts in three
  languages, official help links, a source for every recommendation);
- writes data/campos.csv (one row per field) and
  data/recomendacoes.csv (one row per recommendation, with its source);
- rewrites the generated blocks inside README.md, README.pt-BR.md and
  README.es.md, between the markers <!-- BEGIN:<name> --> and <!-- END:<name> -->.

Usage:
    python scripts/build.py           # validate and write
    python scripts/build.py --check   # validate and fail if anything is out of date

Standard library only. MIT license (see LICENSE-CODE).
"""

from __future__ import annotations

import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "campos.json"
FIELDS_CSV = ROOT / "data" / "campos.csv"
RECS_CSV = ROOT / "data" / "recomendacoes.csv"
READMES = {"en": ROOT / "README.md", "pt": ROOT / "README.pt-BR.md", "es": ROOT / "README.es.md"}
LANGS = ("en", "pt", "es")

SOURCE_TYPES = {
    "google": {"en": "Google guideline", "pt": "Diretriz do Google", "es": "Directriz de Google"},
    "study": {"en": "Public study", "pt": "Estudo público", "es": "Estudio público"},
}
REQUIRED = ("id", "name", "limit", "format", "forbidden", "recommendations", "help", "checked")
OFFICIAL = re.compile(r"https://(support\.google\.com|developers\.google\.com|blog\.google|www\.google\.com|business\.google\.com)/")

HEAD = {
    "matrix": {
        "en": "| Field | Limit or size | Official help |",
        "pt": "| Campo | Limite ou tamanho | Ajuda oficial |",
        "es": "| Campo | Límite o tamaño | Ayuda oficial |",
    },
    "limit": {"en": "Limit or size", "pt": "Limite ou tamanho", "es": "Límite o tamaño"},
    "format": {"en": "Format", "pt": "Formato", "es": "Formato"},
    "forbidden": {
        "en": "Not allowed or may lead to removal or suspension",
        "pt": "Não permitido ou pode levar a remoção ou suspensão",
        "es": "No permitido o puede llevar a retirada o suspensión",
    },
    "recs": {
        "en": "How to fill it in (with source)",
        "pt": "Como preencher (com fonte)",
        "es": "Cómo completarlo (con fuente)",
    },
    "no_recs": {
        "en": "No recommendation with a source was found for this field, so none is given.",
        "pt": "Não foi encontrada recomendação com fonte para este campo, então nenhuma é dada.",
        "es": "No se encontró recomendación con fuente para este campo, así que no se da ninguna.",
    },
    "help": {"en": "Official help", "pt": "Ajuda oficial", "es": "Ayuda oficial"},
    "checked": {"en": "Checked on", "pt": "Conferido em", "es": "Verificado el"},
    "help_link": {"en": "help", "pt": "ajuda", "es": "ayuda"},
    "excluded": {
        "en": "| Field or source | Why it is not in the list |",
        "pt": "| Campo ou fonte | Por que ficou de fora |",
        "es": "| Campo o fuente | Por qué quedó fuera |",
    },
}


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def check_text(where: str, obj: dict) -> None:
    if not isinstance(obj, dict):
        fail(f"{where}: expected an object with pt, en and es")
    for lang in LANGS:
        if not obj.get(lang):
            fail(f"{where}: missing text in {lang}")
        if "|" in obj[lang]:
            fail(f"{where}: text in {lang} contains a pipe")


def load() -> dict:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    seen: set[str] = set()
    for f in data["fields"]:
        fid = f.get("id", "?")
        for key in REQUIRED:
            if key not in f:
                fail(f"{fid}: missing field {key}")
        if fid in seen:
            fail(f"duplicate id {fid}")
        seen.add(fid)
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", fid):
            fail(f"{fid}: id must be kebab-case")
        for key in ("name", "limit", "format"):
            check_text(f"{fid} {key}", f[key])
        if not f["forbidden"]:
            fail(f"{fid}: at least one forbidden item is required")
        for i, item in enumerate(f["forbidden"]):
            check_text(f"{fid} forbidden {i + 1}", item)
        if not f["help"]:
            fail(f"{fid}: at least one official help link is required")
        for h in f["help"]:
            if not OFFICIAL.match(h.get("url", "")):
                fail(f"{fid}: help url must be an official Google page: {h.get('url')}")
            check_text(f"{fid} help title", h.get("title", {}))
        for i, r in enumerate(f["recommendations"]):
            where = f"{fid} recommendation {i + 1}"
            check_text(where, r.get("text", {}))
            if r.get("source_type") not in SOURCE_TYPES:
                fail(f"{where}: source_type must be one of {sorted(SOURCE_TYPES)}")
            if not r.get("source") or "|" in r["source"]:
                fail(f"{where}: source is required and cannot contain a pipe")
            if not r.get("url", "").startswith("https://"):
                fail(f"{where}: url must start with https://")
            if r["source_type"] == "google" and not OFFICIAL.match(r["url"]):
                fail(f"{where}: a Google guideline must link to an official Google page")
            if r["source_type"] == "study" and not re.search(r"\b(19|20)\d\d\b", r["source"]):
                fail(f"{where}: a study source must name the year")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", f["checked"]):
            fail(f"{fid}: checked must be YYYY-MM-DD")
    for e in data["excluded"]:
        check_text(f"excluded {e['name']}", e["reason"])
    return data


def build_fields_csv(data: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["field_id", "field_pt", "field_en", "limit_pt", "limit_en", "limit_es",
                "format_pt", "format_en", "forbidden_pt", "forbidden_en",
                "recommendations", "help_urls", "checked"])
    for f in data["fields"]:
        w.writerow([f["id"], f["name"]["pt"], f["name"]["en"],
                    f["limit"]["pt"], f["limit"]["en"], f["limit"]["es"],
                    f["format"]["pt"], f["format"]["en"],
                    " ; ".join(x["pt"] for x in f["forbidden"]),
                    " ; ".join(x["en"] for x in f["forbidden"]),
                    len(f["recommendations"]),
                    " ; ".join(h["url"] for h in f["help"]), f["checked"]])
    return buf.getvalue()


def build_recs_csv(data: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["field_id", "source_type", "source", "url", "text_pt", "text_en", "text_es", "checked"])
    for f in data["fields"]:
        for r in f["recommendations"]:
            w.writerow([f["id"], r["source_type"], r["source"], r["url"],
                        r["text"]["pt"], r["text"]["en"], r["text"]["es"], f["checked"]])
    return buf.getvalue()


def anchor(text: str) -> str:
    """GitHub-style heading anchor."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)
    return text.replace(" ", "-")


def blocks(data: dict, lang: str) -> dict[str, str]:
    out: dict[str, str] = {}

    lines = [HEAD["matrix"][lang], "|---|---|---|"]
    for f in data["fields"]:
        name = f["name"][lang]
        h = f["help"][0]["url"]
        lines.append(f"| [{name}](#{anchor(name)}) | {f['limit'][lang]} | [{HEAD['help_link'][lang]}]({h}) |")
    out["matrix"] = "\n".join(lines)

    for f in data["fields"]:
        parts = [f"- **{HEAD['limit'][lang]}:** {f['limit'][lang]}",
                 f"- **{HEAD['format'][lang]}:** {f['format'][lang]}", "",
                 f"**{HEAD['forbidden'][lang]}**", ""]
        parts += [f"- {x[lang]}" for x in f["forbidden"]]
        parts += ["", f"**{HEAD['recs'][lang]}**", ""]
        if f["recommendations"]:
            for r in f["recommendations"]:
                label = SOURCE_TYPES[r["source_type"]][lang]
                parts.append(f"- {r['text'][lang]} ({label}: [{r['source']}]({r['url']}))")
        else:
            parts.append(HEAD["no_recs"][lang])
        helps = "; ".join(f"[{h['title'][lang]}]({h['url']})" for h in f["help"])
        parts += ["", f"{HEAD['help'][lang]}: {helps}. {HEAD['checked'][lang]}: {f['checked']}."]
        out[f"field-{f['id']}"] = "\n".join(parts)

    lines = [HEAD["excluded"][lang], "|---|---|"]
    for e in data["excluded"]:
        lines.append(f"| {e['name']} | {e['reason'][lang]} |")
    out["excluded"] = "\n".join(lines)
    return out


def render_readme(text: str, parts: dict[str, str], path: Path) -> str:
    for name, body in parts.items():
        pattern = re.compile(rf"(<!-- BEGIN:{re.escape(name)} -->\n).*?(<!-- END:{re.escape(name)} -->)", re.S)
        if not pattern.search(text):
            fail(f"{path.name}: markers for {name} not found")
        text = pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)
    return text


def main() -> None:
    check = "--check" in sys.argv
    data = load()
    outputs = {FIELDS_CSV: build_fields_csv(data), RECS_CSV: build_recs_csv(data)}
    for lang, path in READMES.items():
        outputs[path] = render_readme(path.read_text(encoding="utf-8"), blocks(data, lang), path)
    stale = []
    for path, content in outputs.items():
        current = path.read_text(encoding="utf-8") if path.exists() else ""
        if current != content:
            stale.append(path.name)
            if not check:
                path.write_text(content, encoding="utf-8", newline="\n")
    if check and stale:
        fail("out of date, run python scripts/build.py: " + ", ".join(stale))
    n_recs = sum(len(f["recommendations"]) for f in data["fields"])
    print(f"ok: {len(data['fields'])} fields, {n_recs} recommendations, {len(data['excluded'])} excluded"
          + ("" if check else f", updated: {', '.join(stale) or 'nothing'}"))


if __name__ == "__main__":
    main()
