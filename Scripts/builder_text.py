"""Builder text helpers: public-text sanitisation and prose utilities.

Iteration 62 extraction from build_website_data.py (behaviour-identical;
source segments moved verbatim by AST slicing). Every function here is
pure: it depends only on its arguments and the stdlib `re`/`csv`/`io`
machines. The builder imports these names so existing call sites are
unchanged. `_trend_note_fixes` deliberately stayed in the builder: it is
consumed by executable trend-note code, not by a helper.
"""
import csv
import io
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Iteration 84: hot sanitiser patterns precompiled once at module load
# (identical pattern strings and flags; avoids per-call re-cache lookups
# in _public_text/_public_phase/_public_batch/_public_body/clean, which
# together run ~400k regex substitutions per builder run).
_RE_PHASE_11 = re.compile(r"Phase 1\.1", re.IGNORECASE)
_RE_PHASE_2 = re.compile(r"Phase 2", re.IGNORECASE)
_RE_PHASE_1 = re.compile(r"Phase 1", re.IGNORECASE)
_RE_PHASE_3 = re.compile(r"Phase 3", re.IGNORECASE)
_RE_NO_SOURCE_BATCH = re.compile(r"[Nn]o source in this batch")
_RE_IN_BATCH = re.compile(r"[Ii]n this batch")
_RE_REGISTRY_JSON = re.compile(r"Data/registry/[A-Za-z0-9_]+\.json")
_RE_TAXONOMY_JSON = re.compile(r"Data/taxonomy/[A-Za-z0-9_]+\.json")
_RE_RELEASES_PATH = re.compile(r"Data/Releases/\S+")
_RE_TEN_GATES_SEARCH = re.compile(r"\b(?:all|the) ten (?:earlier\s+|Phase\s+1\s+)?quality gates are\s+met", re.I)
_RE_TEN_GATES_BODY = re.compile(r"is `COMPLETE` at the earlier depth standard: all (five|six) "
                                r"subfields carry claim-level evidence and all ten quality "
                                r"gates are met from the retrieved sources")
_RE_PARTLY_ADDRESSED = re.compile(r"\bPARTLY_ADDRESSED\b")
_RE_OPEN_PAREN = re.compile(r"([,—]\s*)OPEN(?=\s*\))")
_RE_STAGE_PC_PREFIX = re.compile(r"(^|\.\s+)STAGE\s*[\d.]+\s*/\s*PC-\d{3,4}\s*:\s*([a-z])", re.IGNORECASE)
_RE_STAGE_PC = re.compile(r"\bSTAGE\s*[\d.]+\s*/\s*PC-\d{3,4}\s*:\s*", re.IGNORECASE)
_RE_PC_PREFIX = re.compile(r"(^|\.\s+)PC-\d{3,4}\s*:\s*([a-z])", re.IGNORECASE)
_RE_PC_COLON = re.compile(r"\bPC-\d{3,4}\s*:\s*", re.IGNORECASE)
_RE_PC_BARE = re.compile(r"\s*\bPC-\d{3,4}\b", re.IGNORECASE)
_RE_XREF_TABLE = re.compile(r"cross-reference table Iteration \d+ \([^)]*\):\s*", re.IGNORECASE)
_RE_BIBLIO_CORR = re.compile(r"BIBLIO-ADJUDICATED \(CORR-\d+\):\s*", re.IGNORECASE)
_RE_ITER_RELEASE = re.compile(r"Iteration \d+ \((CONTENT-RELEASE-[^)]+)\)", re.IGNORECASE)
_RE_ITER_DATE = re.compile(r"\bIteration\s+\d+\s*\((\d{4}-\d{2}-\d{2})\)\s*:\s*", re.IGNORECASE)
_RE_ITER_PAREN_START = re.compile(r"^Iteration \d+\s*\([^)]*\)\s*:\s*([a-z])", re.IGNORECASE)
_RE_ITER_PAREN_SENT = re.compile(r"(\.\s+)Iteration \d+\s*\([^)]*\)\s*:\s*([a-z])", re.IGNORECASE)
_RE_ITER_START = re.compile(r"^Iteration \d+\s*:\s*([a-z])", re.IGNORECASE)
_RE_ITER_SENT = re.compile(r"(\.\s+)Iteration \d+\s*:\s*([a-z])", re.IGNORECASE)
_RE_ITER_PAREN = re.compile(r"Iteration \d+\s*\([^)]*\)\s*:\s*", re.IGNORECASE)
_RE_ITER_COLON = re.compile(r"Iteration \d+\s*:\s*", re.IGNORECASE)
_RE_ITER_PAREN_TAIL = re.compile(r"\s*\(Iteration \d+[^)]*\)", re.IGNORECASE)
_RE_CORR_PAREN = re.compile(r"\s*\(CORR-\d+(?:,\s*Iteration \d+)?\)", re.IGNORECASE)
_RE_AUD_PAREN = re.compile(r"\s*\(AUD\d+-\d+\)", re.IGNORECASE)
_RE_ITER_BARE = re.compile(r"\bIteration \d+\b", re.IGNORECASE)
_RE_CORR_BARE = re.compile(r"\bCORR-\d+\b", re.IGNORECASE)
_RE_AUD_BARE = re.compile(r"\bAUD\d+-\d+\b", re.IGNORECASE)
_RE_STAGE_BARE = re.compile(r"Stage[-\s]\d+(?:\.\d+)?", re.IGNORECASE)
_RE_IN_RELEASE = re.compile(r"\bin CONTENT-RELEASE-[\d.]+\s+")
_RE_RELEASE_TO = re.compile(r"\bCONTENT-RELEASE-[\d.]+\s+to\s+")
_RE_RELEASE_COLON = re.compile(r"\s*\bCONTENT-RELEASE-[\d.]+:\s*")
_RE_IN_CLOSE_PAREN = re.compile(r"\s+in\s*\)")
_RE_EMPTY_PAREN = re.compile(r"\(\s*\)")
_RE_SPACES_TABS = re.compile(r"[ \t]+")
_RE_IN_PUNCT = re.compile(r"\s+in\s*([.;,:])")
_RE_IN_END = re.compile(r"\s+in\s*$")
_RE_SPACE_PUNCT = re.compile(r" ([.,;:])")
_RE_LEAD_PUNCT = re.compile(r"^[:;,\s]+")
_RE_FIRST_WORD = re.compile(r"[A-Za-z]+")
_RE_CLEAN_MATH_BLOCK = re.compile(r"\$\$.*?\$\$", re.S)
_RE_CLEAN_MATH_INLINE = re.compile(r"\$([^$]{0,400})\$")
_RE_CLEAN_MARKER = re.compile(r"\[(?:CLM|SRC|QST|SUB|FLD|TOP|MTH|TEC|PRC|APP)-[A-Za-z0-9_-]+\]")
_RE_CLEAN_MD_CHARS = re.compile(r"[#*`>\[\]|_]")
_RE_CLEAN_DASHES = re.compile(r"[\u2010-\u2015\u2212]")
_RE_CLEAN_SLASHES = re.compile(r"[-/]+")


def _public_phase(text):
    out = text
    out = out.replace("listed in Phase 2 Research Activity dimension",
                      "listed in the source faculty profile's research-activity record")
    out = out.replace("from Phase 1 faculty table", "from the source faculty table")
    out = out.replace("title not stated in the Phase 2 profile",
                      "title not stated in the source faculty profile")
    out = out.replace("Reconciled in Phase 3:", "Reconciled:")
    out = out.replace("publication-title match Iteration", "publication-title match: Iteration")
    # Case-insensitive with the digit anchor kept: ordinary scientific uses
    # of "phase" without a following project number are untouched (census:
    # no phase+digit in claim statements or beginner summaries).
    out = _RE_PHASE_11.sub("earlier", out)
    out = _RE_PHASE_2.sub("source profile", out)
    out = _RE_PHASE_1.sub("earlier", out)
    out = _RE_PHASE_3.sub("final synthesis", out)
    return out


def _public_batch(text):
    # Iteration 44 (R-04): "in this batch" is internal production wording for
    # "in the sources consulted when this collection was assembled". The
    # replacements preserve meaning and grammar; scientific uses of "batch"
    # (batch reactor, fed-batch) never match because the match requires the
    # exact phrase "in this batch" / "No source in this batch".
    if not isinstance(text, str) or not text:
        return text

    def _no_source(m):
        return ("No consulted source" if m.group(0)[0].isupper()
                else "no consulted source")

    out = _RE_NO_SOURCE_BATCH.sub(_no_source, text)

    def _in_batch(m):
        return ("In the sources consulted for this collection"
                if m.group(0)[0].isupper()
                else "in the sources consulted for this collection")

    return _RE_IN_BATCH.sub(_in_batch, out)


def _public_body(text):
    # Iteration 44 (R-04): derived field-document bodies get the phase/batch
    # hygiene plus internal file-path and quality-gate wording replacements.
    # Scientific prose is otherwise untouched; front matter is handled by the
    # caller separately and is not rendered as body text.
    out = _public_batch(_public_phase(text))
    out = _RE_REGISTRY_JSON.sub("the collection's source records", out)
    out = _RE_TAXONOMY_JSON.sub("this collection", out)
    out = _RE_RELEASES_PATH.sub("this collection", out)
    # Front-matter coverage variants (search-index field text only; the
    # rendered body instances are handled by the exact rule below):
    # "all ten (earlier/Phase 1) quality gates are met" is internal
    # production vocabulary, replaced with the same plain wording.
    out = _RE_TEN_GATES_SEARCH.sub("the collection's documentation checks are met", out)
    out = _RE_TEN_GATES_BODY.sub(
                 r"is marked `COMPLETE`: all \1 subfields carry claim-level "
                 r"evidence and the collection's documentation checks are met "
                 r"from the retrieved sources", out)
    # Iteration 50: machine status tokens embedded in derived field-doc
    # prose are presentation vocabulary, not scientific content. The
    # sentinel means exactly "no citable data in the consulted sources";
    # question-status parentheticals ("(`QST-…`, OPEN)") read in words.
    # Canonical release documents are untouched; this derived copy only.
    out = out.replace("NO_CITABLE_DATA_FOUND",
                      "no citable data in the consulted sources")
    out = _RE_PARTLY_ADDRESSED.sub("partly addressed", out)
    out = _RE_OPEN_PAREN.sub(r"\1open", out)
    return out


def _public_text(text, collapse=True):
    if not isinstance(text, str) or not text:
        return text
    out = _public_batch(_public_phase(text))
    # Iteration 41 (AUD40-01): review-stage prefixes such as
    # "STAGE 5.3 / PC-0011: ..." and standalone review IDs ("PC-0009: ...")
    # are internal workflow tags. All patterns in this function require a
    # digit/ID anchor, so ordinary scientific uses of stage/phase/iteration
    # (e.g. "liquid phase", "first stage") are never touched; a census of
    # claim statements and beginner summaries found zero digit-anchored
    # scientific uses. Sentence-initial removals capitalise the exposed word.
    out = _RE_STAGE_PC_PREFIX.sub(
                 lambda m: m.group(1) + m.group(2).upper(), out)
    out = _RE_STAGE_PC.sub("", out)
    out = _RE_PC_PREFIX.sub(
                 lambda m: m.group(1) + m.group(2).upper(), out)
    out = _RE_PC_COLON.sub("", out)
    out = _RE_PC_BARE.sub("", out)
    out = _RE_XREF_TABLE.sub("cross-reference table: ", out)
    out = _RE_BIBLIO_CORR.sub("", out)
    out = _RE_ITER_RELEASE.sub(r"\1", out)
    # Date-anchored inspection stamps ("ITERATION 16 (2026-12-17): ...") keep
    # their date; only the workflow token is removed.
    out = _RE_ITER_DATE.sub(r"(\1): ", out)
    # Sentence-initial removals capitalise the exposed word; mid-sentence
    # removals (below) leave following case untouched, so abbreviations in
    # locator fragments (pp., Fig., e.g.) are never altered.
    out = _RE_ITER_PAREN_START.sub(
                 lambda m: m.group(1).upper(), out)
    out = _RE_ITER_PAREN_SENT.sub(
                 lambda m: m.group(1) + m.group(2).upper(), out)
    out = _RE_ITER_START.sub(
                 lambda m: m.group(1).upper(), out)
    out = _RE_ITER_SENT.sub(
                 lambda m: m.group(1) + m.group(2).upper(), out)
    out = _RE_ITER_PAREN.sub("", out)
    out = _RE_ITER_COLON.sub("", out)
    out = _RE_ITER_PAREN_TAIL.sub("", out)
    out = _RE_CORR_PAREN.sub("", out)
    out = _RE_AUD_PAREN.sub("", out)
    # Bare digit-anchored forms ("in Iteration 33", "Stage 1") also occur
    # in the note corpus and are workflow tags there. A census of the
    # scientific corpora this function touches (claim statements, beginner
    # summaries, field documents) found zero digit-anchored scientific uses
    # of stage/phase/iteration, while every digit-anchored occurrence in
    # the note fields was a workflow tag; the digit anchor is therefore the
    # contextual discriminator, and undigitised scientific wording
    # ("liquid phase", "first stage", "two-stage") is never affected.
    out = _RE_ITER_BARE.sub("", out)
    out = _RE_CORR_BARE.sub("", out)
    out = _RE_AUD_BARE.sub("", out)
    out = _RE_STAGE_BARE.sub("", out)
    # Iteration 44 (R-04): release-history prefixes in note fields
    # ("CONTENT-RELEASE-1.1: sole publication evidence...", "Sourced in
    # CONTENT-RELEASE-1.6 to SRC-...") are internal production history.
    # The scientific substance that follows is preserved verbatim. These
    # rules run only inside this note-field sanitiser, never on
    # template-generated provenance lines (About/Datasets/release footer).
    # Adjudication outcomes stated in the present tense (Iteration 44,
    # R-04): "PRIMARY downgraded/withdrawn" narrates a tier change; the
    # recorded tier itself is unchanged and the basis sentence that
    # follows is preserved verbatim.
    out = out.replace("; PRIMARY downgraded.",
                      "; PRIMARY is not retained on this evidence alone.")
    out = out.replace("PRIMARY withdrawn —", "PRIMARY not retained —")
    out = out.replace("PRIMARY withdrawn -", "PRIMARY not retained -")
    out = _RE_IN_RELEASE.sub("", out)
    out = _RE_RELEASE_TO.sub("to ", out)
    out = _RE_RELEASE_COLON.sub(" ", out)
    out = _RE_IN_CLOSE_PAREN.sub(")", out)
    out = _RE_EMPTY_PAREN.sub("", out)
    if collapse:
        out = _RE_SPACES_TABS.sub(" ", out)
    out = _RE_IN_PUNCT.sub(r"\1", out)
    out = _RE_IN_END.sub("", out.strip())
    out = _RE_SPACE_PUNCT.sub(r"\1", out)
    out = out.strip()
    out = _RE_LEAD_PUNCT.sub("", out)
    # Capitalise a string-initial lowercase word of sentence length only:
    # short leading tokens are abbreviations/fragments (npj, pp.) and keep
    # their recorded casing.
    _first_word = _RE_FIRST_WORD.match(out)
    if out and out[0].islower() and _first_word and len(_first_word.group(0)) >= 4:
        out = out[0].upper() + out[1:]
    return out


def _sanitise_fields(records, field_names):
    for _rec in records or []:
        if not isinstance(_rec, dict):
            continue
        for _f in field_names:
            _v = _rec.get(_f)
            if isinstance(_v, str):
                _rec[_f] = _public_text(_v)
            elif isinstance(_v, list):
                _rec[_f] = [_public_text(x) if isinstance(x, str) else x for x in _v]


def _sanitise_strings(obj):
    if isinstance(obj, str):
        return _public_text(obj)
    if isinstance(obj, dict):
        return {k: _sanitise_strings(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_sanitise_strings(v) for v in obj]
    return obj


def _sanitise_keys(obj, key_names):
    if isinstance(obj, dict):
        return {k: (_public_text(v) if k in key_names and isinstance(v, str)
                    else [_public_text(x) if isinstance(x, str) else x for x in v]
                    if k in key_names and isinstance(v, list)
                    else _sanitise_keys(v, key_names))
                for k, v in obj.items()}
    if isinstance(obj, list):
        return [_sanitise_keys(v, key_names) for v in obj]
    return obj


def _sanitise_fields_batch(records, field_names):
    # Iteration 44 (R-04): narrow batch-wording hygiene for fields whose
    # scientific wording must otherwise remain verbatim (claim statements
    # and locators, topic descriptions).
    for _rec in records or []:
        if not isinstance(_rec, dict):
            continue
        for _f in field_names:
            if isinstance(_rec.get(_f), str):
                _rec[_f] = _public_batch(_rec[_f])


_BASIS_WORDS = {
    "AUTHORSHIP_PARTIALLY_VERIFIED": "partially verified authorship",
    "AUTHORSHIP_VERIFIED": "verified authorship",
    "PLACEHOLDER_DOI_CONFIRMED": "placeholder DOI confirmed",
    "AUTHORSHIP_AMBIGUOUS": "ambiguous authorship",
    "AUTHORSHIP_UNVERIFIABLE": "authorship not verified",
    "RETAIN_PRIMARY": "primary link retained",
}


def _basis_words(_b):
    for _code, _words in _BASIS_WORDS.items():
        _b = _b.replace(_code, _words)
    return _b


def clean(t, limit=1200):
    t = str(t or "")
    t = _RE_CLEAN_MATH_BLOCK.sub(" ", t)
    t = _RE_CLEAN_MATH_INLINE.sub(r" \1 ", t)
    t = _RE_CLEAN_MARKER.sub(" ", t)
    t = _RE_CLEAN_MD_CHARS.sub(" ", t)
    t = _RE_CLEAN_DASHES.sub("-", t)
    t = _RE_CLEAN_SLASHES.sub(" ", t)
    return " ".join(t.split())[:limit]


def capids(ids, n=8):
    return list(dict.fromkeys(x for x in ids if x))[:n]


def short(text, n=150):
    s = " ".join(str(text or "").split())
    if len(s) <= n:
        return s
    # Iteration 99 (I95B-06): cut at the last word boundary inside the
    # budget so words and identifiers (e.g. FLD-EN-02) are never severed
    # mid-token. The ellipsis signals omitted text; the full wording
    # remains on the canonical record page.
    head = s[:n]
    cut = head.rsplit(" ", 1)[0].rstrip(",;:") if " " in head else head
    return cut + "\u2026"


def _norm_simple(s):
    return " ".join(re.sub(r"[^a-z0-9]+", " ", str(s or "").lower()).split())


def _def_expansions(name, definition):
    """Acronym expansions stated verbatim at the head of a canonical
    vocabulary definition, in either order: 'Computational fluid
    dynamics (CFD): ...' (name is the acronym) or 'Redox-flow battery
    (RFB): ...' (name is the expansion). Only the recorded wording is
    reused; nothing is inferred beyond the definition's own head."""
    out = []
    d = str(definition or "").strip()
    nname = _norm_simple(name)
    m = re.match(r"^(.{3,90}?)\s*\(([^)]{1,40})\)\s*:", d)
    if m:
        head, paren = m.group(1).strip(), m.group(2).strip()
        if _norm_simple(paren) == nname and _norm_simple(head) != nname:
            out.append(head)
        elif _norm_simple(head) == nname and _norm_simple(paren) != nname:
            out.append(paren)
        elif _norm_simple(paren) in nname.split() and _norm_simple(head) != nname:
            out.append(head)
    return out


def _vocab_aliases(rec):
    """Recorded vocabulary aliases for search, minus internal working
    IDs (e.g. 'MTH-BI-NEW-01', 'MTH-PS-03') which are production labels,
    not public names, plus definition-head expansions."""
    out = []
    for a in rec.get("aliases") or []:
        a = str(a)
        if re.match(r"^MTH-[A-Z]+-(NEW-)?\d+$", a):
            continue
        if _norm_simple(a) != _norm_simple(rec.get("name")):
            out.append(a)
    out += _def_expansions(rec.get("name", ""), rec.get("definition", ""))
    return list(dict.fromkeys(out))


def _edu_search_text(entry):
    if not entry:
        return ""
    parts = [entry.get("intuitive_summary", ""), entry.get("educational_explanation", ""),
             entry.get("operating_principle", ""), entry.get("engineering_purpose", "")]
    return clean(" ".join(p for p in parts if p), 1200)


def _md_section(text, letter):
    m = re.search(r"^## " + letter + r"\..*?$", text, re.M)
    if not m:
        return ""
    rest = text[m.end():]
    nxt = re.search(r"^## ", rest, re.M)
    return rest[:nxt.start()] if nxt else rest


def _expand_shorthand_ids(section_text, prefix, valid_ids):
    found = set()
    for m in re.finditer(prefix + r"-(\d{3}(?:/\d{3})*)", section_text):
        for num in m.group(1).split("/"):
            cand = "%s-%s" % (prefix, num)
            if cand in valid_ids:
                found.add(cand)
    return found


def _prose_from_markdown(md_text):
    lines = []
    for line in md_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("|") or re.match(r"^#{1,6}\s", stripped):
            continue
        lines.append(line)
    text = " ".join(" ".join(lines).split())
    text = re.sub(r"\[(?:CLM|SRC|QST)-[A-Za-z0-9_-]+\]", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[#*`>]", " ", text)
    # Iteration 50: markup characters above become spaces, so an inline
    # code ID in parentheses ("(`FLD-RE-07`)") would render "( FLD-RE-07 )".
    # Re-join parenthesis boundaries before collapsing whitespace.
    text = re.sub(r"\(\s+", "(", text)
    text = re.sub(r"\s+\)", ")", text)
    text = re.sub(r"\s+([,.;:])", r"\1", text)
    # Iteration 50: marker removal can leave ",." (comma only separated
    # two removed markers); the sentence continues with ".".
    text = re.sub(r"[,;:]\s*\.(?!\d)", ".", text)
    text = re.sub(r"\b(in|from|via|using|see|of)\s+(?=[,.;]|$)", "", text)
    text = re.sub(r"\s+/\s*(?=[,.;])", "", text)
    text = re.sub(r"\(\s*\)", "", text)
    return " ".join(text.split())


def _beginner_summary(section_a_text, max_words=240):
    prose = _prose_from_markdown(section_a_text)
    words = prose.split()
    truncated = False
    if len(words) > max_words:
        cut = " ".join(words[:max_words])
        # end at the last sentence boundary within the budget
        bounds = [m.end() for m in re.finditer(r"[.!?](?=\s|$)", cut)]
        if bounds:
            cut = cut[:bounds[-1]].strip()
        prose = cut
        truncated = True
    return {"text": prose, "word_count": len(prose.split()), "truncated": truncated,
            "source": "Section A (Overview and scope) of this field's release document, verbatim prose with markup removed"}


def _detail_text(t):
    # Iteration 44 (R-04): guide detail strings strip bracketed citation
    # markers (e.g. a definition ending "[CLM-PS00029]") so no literal
    # bracket ID reaches a rendered list; the cited claim stays linked
    # from the field document's own reference handling.
    t = re.sub(r"\[(?:CLM|SRC|QST)-[A-Za-z0-9_-]+\]", "", str(t or ""))
    return " ".join(t.split())


def _subfield_scope(section_c, sub_id, sub_name, topic_names):
    # Iteration 44 (R-05): verbatim scope phrase for one indicative
    # subfield, taken from the parent field document's Section C line
    # that names the subfield (table cell or bullet text). No prose is
    # authored here; when the line only names a topic, the topic name
    # is the scope fallback. Returns "" when no usable phrase exists.
    if not section_c or not sub_id:
        return ""
    lines = [l.strip() for l in section_c.splitlines() if l.strip()]
    hit = None
    for l in lines:
        if sub_id in l:
            hit = l
            break
    if hit is None and sub_name:
        for l in lines:
            if re.search(r"\b" + re.escape(sub_name) + r"\b", l, re.I):
                hit = l
                break
    if hit is None:
        return ""
    def _clean(t):
        t = t.replace("**", "").replace("`", "")
        t = re.sub(r"^-\s+", "", t)
        t = re.sub(r"^" + re.escape(sub_id) + r"\s+", "", t)
        if sub_name and t.lower().startswith(sub_name.lower()):
            t = t[len(sub_name):]
        t = re.sub(r"^[\s—–\-:]+", "", t)
        t = re.sub(r"\[(?:CLM|SRC|QST)-[A-Za-z0-9_-]+\]", "", t)
        t = re.sub(r"\((?:TOP|QST|CLM|SRC|SUB|FLD)-[^)]*\)", "", t)
        t = re.sub(r"[#*]", "", t)
        t = re.sub(r"\s+", " ", t).strip(" -|")
        t = re.sub(r"\s+([,.;])", r"\1", t).strip()
        return t

    scope = ""
    if hit.startswith("|"):
        cells = [c.strip() for c in hit.strip("|").split("|") if c.strip()]
        # Scope is usually the last cell, but some documents add an
        # Evidence column of bracketed claim IDs after it: take the
        # first cell (right to left, past the ID/name columns) that
        # cleans to real text; a lone TOP- id falls back to topic name.
        for cand in reversed(cells[1:]) if len(cells) >= 3 else [hit]:
            cleaned = _clean(cand)
            if re.fullmatch(r"(?:TOP|QST)-[A-Z0-9-]+", cleaned or ""):
                m = re.search(r"\b(TOP-[A-Z]{2}-\d+)\b", cand)
                scope = topic_names.get(m.group(1), "") if m else ""
                break
            if cleaned:
                scope = cleaned
                break
    else:
        scope = _clean(hit)
    if not scope:
        m = re.search(r"\b(TOP-[A-Z]{2}-\d+)\b", hit)
        scope = topic_names.get(m.group(1), "") if m else ""
    if len(scope) > 260:
        scope = scope[:260].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    if scope and scope[0].islower():
        scope = scope[0].upper() + scope[1:]
    return scope


def _csv_cell(v):
    if v is None:
        return ""
    if isinstance(v, list):
        return "; ".join(_csv_cell(x) for x in v)
    if isinstance(v, dict):
        return json.dumps(v, ensure_ascii=False, separators=(",", ":"))
    return v


def write_csv(path, rows, extra_fields=None):
    fields = []
    for r in rows:
        for k in r.keys():
            if k not in fields:
                fields.append(k)
    for k in (extra_fields or []):
        if k not in fields:
            fields.append(k)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=fields, extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow({k: _csv_cell(r.get(k, "")) for k in fields})
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="") as f:
        f.write(buf.getvalue())


def bib_escape(text):
    return str(text or "").replace("{", "").replace("}", "").replace("\\", "")


def _gloss_text(rec):
    # Light cleaning only (markers/whitespace): hyphens and slashes in
    # the canonical wording are preserved, unlike the search `clean()`.
    d = str(rec.get("definition") or rec.get("description") or "")
    d = re.sub(r"\[(?:CLM|SRC|QST|SUB|FLD|TOP|MTH|TEC|PRC|APP)-[A-Za-z0-9_-]+\]", " ", d)
    d = re.sub(r"\s+", " ", d).strip()
    if len(d.split()) < 15:
        return ""
    head, sep, rest = d.partition(": ")
    if sep and len(head.split()) <= 12 and len(head) <= 130:
        d = rest
    d = re.sub(r"\s*\([^)]*\b(?:19|20)\d{2}\)\s*\.?\s*$", "", d).strip()
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", d) if s.strip()]
    gloss = " ".join(sentences[:2])
    if len(gloss.split()) > 55 and sentences:
        gloss = sentences[0]
    gloss = gloss.strip().rstrip(".")
    if not gloss:
        return ""
    return gloss[0].upper() + gloss[1:] + "."
