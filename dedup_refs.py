#!/usr/bin/env python3
"""
Deduplicação multi-fonte do corpus da revisão de escopo (v2 — corpus reconciliado).

Fontes escaneadas:
  - RIS:    cochranelibrary/, Google Scholar/, Web Of Science/, Scopus/,
            01_exportacoes_brutas/, 03_incluidos_revisao_anterior/
  - NBIB:   02_pubmed_nbib/, 04_pubmed_string_nbib/
  - BibTeX: CINAHL-EBSCO/

Chave de deduplicação (em ordem de prioridade):
  1. DOI normalizado (lowercase, sem prefixo https://doi.org/)
  2. PubMed ID (apenas valores puramente numéricos)
  3. Similaridade de título normalizado >= 0.88 (difflib.SequenceMatcher)

Nota: wos_string 1.ris (versão original, 365 registros) é IGNORADO propositalmente —
substituído por "wos_string 1 arrumada.ris" (741 registros, versão corrigida
fornecida pela equipe em 2026-07-24, PR #4).
"""

import os
import re
import glob
import difflib

BASE_DIR = (
    "/Users/rbnet/Library/CloudStorage/Dropbox/Docs/MestradoUSF/"
    "RevisaoSpeech/contexto/bases"
)
OUTPUT_RIS = os.path.join(BASE_DIR, "00_IMPORTAR_RAYYAN", "merged_dedup_Jul11-2026.ris")

SKIP_NAMES = {"merged_dedup_Jul6-2026.ris", "merged_dedup_Jul11-2026.ris", "pubmed-tmp.txt"}
SKIP_PATHS = {
    os.path.join(BASE_DIR, "Web Of Science", "wos_string 1.ris"),  # substituído por "arrumada"
}

RIS_DIRS = [
    "cochranelibrary",
    "Google Scholar",
    "Web Of Science",
    "Scopus",
    "01_exportacoes_brutas",
    "03_incluidos_revisao_anterior",
]
NBIB_DIRS = [
    "02_pubmed_nbib",
    "04_pubmed_string_nbib",
]
BIBTEX_DIRS = [
    "CINAHL-EBSCO",
]

# ── Normalização ──────────────────────────────────────────────────────────

def norm_doi(doi):
    doi = doi.strip().lower()
    doi = re.sub(r'^https?://(dx\.)?doi\.org/', '', doi)
    return doi.strip('. ')

def norm_title(title):
    t = title.lower()
    t = re.sub(r'[^a-z0-9 ]', ' ', t)
    t = re.sub(r'\s+', ' ', t).strip()
    return t

def title_sim(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio()

# ── Parser RIS ────────────────────────────────────────────────────────────

def parse_ris(path):
    records = []
    with open(path, encoding='utf-8', errors='replace') as f:
        content = f.read()
    for raw in re.split(r'\nER\s*-[^\n]*', content):
        raw = raw.strip()
        if not raw:
            continue
        rec = {'title': '', 'authors': [], 'year': '', 'journal': '',
               'doi': '', 'pmid': '', 'abstract': '', 'keywords': '', 'source': path}
        ab_parts = []
        for line in raw.split('\n'):
            m = re.match(r'^([A-Z][A-Z0-9])\s{1,3}-\s*(.*)', line)
            if not m:
                continue
            tag, val = m.group(1), m.group(2).strip()
            if   tag in ('TI', 'T1') and not rec['title']:  rec['title'] = val
            elif tag in ('AU', 'A1'):                        rec['authors'].append(val)
            elif tag in ('PY', 'Y1'):
                m2 = re.match(r'(\d{4})', val)
                if m2: rec['year'] = m2.group(1)
            elif tag in ('T2', 'JO', 'JF') and not rec['journal']: rec['journal'] = val
            elif tag in ('DO', 'DOI'):                       rec['doi'] = norm_doi(val)
            elif tag == 'AN' and re.match(r'^\d+$', val):    rec['pmid'] = val
            elif tag in ('AB', 'N2'):                        ab_parts.append(val)
            elif tag in ('KW', 'DE'):
                rec['keywords'] += ('; ' if rec['keywords'] else '') + val
        rec['abstract'] = ' '.join(ab_parts)
        if rec['title'] or rec['doi']:
            records.append(rec)
    return records

# ── Parser NBIB (PubMed MEDLINE) ─────────────────────────────────────────

def parse_nbib(path):
    records = []
    with open(path, encoding='utf-8', errors='replace') as f:
        content = f.read()
    for raw in re.split(r'\n(?=PMID- )', content):
        raw = raw.strip()
        if not raw or not raw.startswith('PMID-'):
            continue
        rec = {'title': '', 'authors': [], 'year': '', 'journal': '',
               'doi': '', 'pmid': '', 'abstract': '', 'keywords': '', 'source': path}
        ab_parts = []
        cur_tag, cur_val = None, ''
        def flush():
            if cur_tag == 'PMID':   rec['pmid'] = cur_val.strip()
            elif cur_tag == 'TI' and not rec['title']: rec['title'] = cur_val.strip()
            elif cur_tag == 'FAU':  rec['authors'].append(cur_val.strip())
            elif cur_tag == 'DP':
                m2 = re.match(r'(\d{4})', cur_val.strip())
                if m2: rec['year'] = m2.group(1)
            elif cur_tag == 'JT' and not rec['journal']: rec['journal'] = cur_val.strip()
            elif cur_tag == 'LID' and '[doi]' in cur_val:
                rec['doi'] = norm_doi(cur_val.replace('[doi]', ''))
            elif cur_tag == 'AID' and '[doi]' in cur_val and not rec['doi']:
                rec['doi'] = norm_doi(cur_val.replace('[doi]', ''))
            elif cur_tag == 'AB':   ab_parts.append(cur_val.strip())
            elif cur_tag == 'MH':
                rec['keywords'] += ('; ' if rec['keywords'] else '') + cur_val.strip()
        for line in raw.split('\n'):
            m = re.match(r'^([A-Z]{2,4})\s*-\s?(.*)', line)
            if m:
                flush()
                cur_tag, cur_val = m.group(1), m.group(2)
            elif line.startswith('      '):
                cur_val += ' ' + line.strip()
        flush()
        rec['abstract'] = ' '.join(ab_parts)
        if rec['title'] or rec['doi'] or rec['pmid']:
            records.append(rec)
    return records

# ── Parser BibTeX ─────────────────────────────────────────────────────────

FIELD_RE = re.compile(
    r'^\s*(\w+)\s*=\s*("(?:[^"\\]|\\.)*"|{(?:[^{}]|{[^{}]*})*})',
    re.MULTILINE,
)

def parse_bibtex(path):
    records = []
    with open(path, encoding='utf-8', errors='replace') as f:
        content = f.read()
    for entry in re.split(r'@\w+\{', content)[1:]:
        rec = {'title': '', 'authors': [], 'year': '', 'journal': '',
               'doi': '', 'pmid': '', 'abstract': '', 'keywords': '', 'source': path}
        for m in FIELD_RE.finditer(entry):
            field = m.group(1).lower()
            val = m.group(2).strip('{}"').strip()
            val = re.sub(r'\s+', ' ', val)
            if   field == 'title':    rec['title'] = val
            elif field == 'author':   rec['authors'] = re.split(r'\s+and\s+', val)
            elif field == 'year':
                m2 = re.match(r'(\d{4})', val)
                if m2: rec['year'] = m2.group(1)
            elif field == 'journal':  rec['journal'] = val
            elif field == 'doi':      rec['doi'] = norm_doi(val)
            elif field == 'abstract': rec['abstract'] = val
            elif field == 'keywords': rec['keywords'] = val
        if rec['title'] or rec['doi']:
            records.append(rec)
    return records

# ── Carregamento ──────────────────────────────────────────────────────────

def load_all():
    all_records = []
    print("Loading files...")

    def iter_files(dirname, exts):
        d = os.path.join(BASE_DIR, dirname)
        if not os.path.isdir(d):
            return
        for ext in exts:
            for path in sorted(glob.glob(os.path.join(d, f"*{ext}"))):
                if os.path.basename(path) in SKIP_NAMES or path in SKIP_PATHS:
                    continue
                yield path

    for d in RIS_DIRS:
        for path in iter_files(d, ['.ris', '.RIS']):
            recs = parse_ris(path)
            print(f"  RIS    {d}/{os.path.basename(path):<55} {len(recs):5d}")
            all_records.extend(recs)

    for d in NBIB_DIRS:
        for path in iter_files(d, ['.nbib', '.NBIB']):
            recs = parse_nbib(path)
            print(f"  NBIB   {d}/{os.path.basename(path):<55} {len(recs):5d}")
            all_records.extend(recs)

    for d in BIBTEX_DIRS:
        for path in iter_files(d, ['.bibtex', '.bib']):
            recs = parse_bibtex(path)
            print(f"  BibTeX {d}/{os.path.basename(path):<55} {len(recs):5d}")
            all_records.extend(recs)

    return all_records

# ── Deduplicação ──────────────────────────────────────────────────────────

def dedup(records):
    by_doi = {}
    by_pmid = {}
    kept = []
    kept_titles = []  # (norm_title, index in kept)

    for rec in records:
        doi = rec['doi']
        pmid = rec['pmid']
        nt = norm_title(rec['title']) if rec['title'] else ''

        dup_idx = None
        if doi and doi in by_doi:
            dup_idx = by_doi[doi]
        elif pmid and pmid in by_pmid:
            dup_idx = by_pmid[pmid]
        elif nt:
            for kt, idx in kept_titles:
                if title_sim(nt, kt) >= 0.88:
                    dup_idx = idx
                    break

        if dup_idx is not None:
            # Enriquecer registro existente com DOI/PMID/abstract se estiver faltando
            if doi and not kept[dup_idx]['doi']:
                kept[dup_idx]['doi'] = doi
            if pmid and not kept[dup_idx]['pmid']:
                kept[dup_idx]['pmid'] = pmid
            if rec['abstract'] and not kept[dup_idx]['abstract']:
                kept[dup_idx]['abstract'] = rec['abstract']
            if doi: by_doi[doi] = dup_idx
            if pmid: by_pmid[pmid] = dup_idx
            continue

        idx = len(kept)
        kept.append(rec)
        if nt: kept_titles.append((nt, idx))
        if doi: by_doi[doi] = idx
        if pmid: by_pmid[pmid] = idx

    return kept

# ── Escrita RIS ───────────────────────────────────────────────────────────

def write_ris(records, path):
    with open(path, 'w', encoding='utf-8') as f:
        for rec in records:
            f.write("TY  - JOUR\n")
            if rec['title']:   f.write(f"TI  - {rec['title']}\n")
            for au in rec['authors']:
                f.write(f"AU  - {au}\n")
            if rec['year']:    f.write(f"PY  - {rec['year']}\n")
            if rec['journal']: f.write(f"T2  - {rec['journal']}\n")
            if rec['doi']:     f.write(f"DO  - {rec['doi']}\n")
            if rec['pmid']:    f.write(f"AN  - {rec['pmid']}\n")
            if rec['abstract']:f.write(f"AB  - {rec['abstract']}\n")
            if rec['keywords']:f.write(f"KW  - {rec['keywords']}\n")
            f.write("ER  - \n\n")

# ── Main ──────────────────────────────────────────────────────────────────

def main():
    records = load_all()
    total = len(records)
    print(f"\nTotal loaded   : {total:5d}")

    unique = dedup(records)
    n_unique = len(unique)
    print(f"After dedup    : {n_unique:5d}  ({total - n_unique} duplicates removed)")
    print(f"  with abstract: {sum(1 for r in unique if r['abstract'])}")
    print(f"  with DOI     : {sum(1 for r in unique if r['doi'])}")
    print(f"  with PMID    : {sum(1 for r in unique if r['pmid'])}")

    os.makedirs(os.path.dirname(OUTPUT_RIS), exist_ok=True)
    write_ris(unique, OUTPUT_RIS)
    print(f"\nOutput: {OUTPUT_RIS}")

if __name__ == '__main__':
    main()
