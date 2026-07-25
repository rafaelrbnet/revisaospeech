#!/usr/bin/env python3
"""
Pre-screening de referências para revisão de escopo via Ollama (qwen2.5-coder:14b).

Scoping Review: "Speech Analytics and NLP Applied to Clinical Communication"

Saída: triagem_resultados.csv
Retomável: registros já processados são pulados automaticamente.

Uso:
    python3 triagem_ollama.py                   # processa tudo
    python3 triagem_ollama.py --limit 100       # processa apenas 100 registros
    python3 triagem_ollama.py --stats           # mostra estatísticas do CSV atual
"""

import json
import csv
import re
import os
import sys
import time
import argparse
import urllib.request
import urllib.error
from datetime import datetime

# ── Configuração ──────────────────────────────────────────────────────────────

MERGED_RIS = (
    "/Users/rbnet/Library/CloudStorage/Dropbox/Docs/MestradoUSF/"
    "RevisaoSpeech/contexto/bases/00_IMPORTAR_RAYYAN/merged_dedup_Jul11-2026.ris"
)
OUTPUT_CSV = (
    "/Users/rbnet/Library/CloudStorage/Dropbox/Docs/MestradoUSF/"
    "RevisaoSpeech/triagem_resultados.csv"
)
OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL      = "qwen2.5-coder:14b"
TIMEOUT    = 120   # segundos por requisição
DELAY      = 0.3   # segundos entre requisições

# ── Critérios de triagem ──────────────────────────────────────────────────────

SYSTEM_PROMPT = """\
You are an expert screener for a scoping review titled:
"Speech Analytics and Natural Language Processing Applied to Clinical Communication"

The review maps computational methods (speech analytics, ASR, NLP, LLMs) applied to
clinical communication in any form — spoken OR written — in healthcare settings.
It also includes studies about the quality, barriers, and outcomes of clinical
communication that provide context for technology applications.

INCLUDE if the study is about ANY of the following:
- Speech analytics, ASR, voice recognition in any clinical or healthcare context
- NLP or LLMs applied to clinical text, notes, conversations, or patient-generated data
- Digital scribes, ambient documentation, clinical transcription or summarization
- Doctor–patient / clinician–patient / therapeutic communication (quality, analysis, outcomes)
- Vocal biomarkers, speech features for clinical assessment or monitoring
- Clinical information extraction, named entity recognition in health records
- Patient communication tools, shared decision-making supported by technology
- Reviews, frameworks, or guidelines on clinical NLP or speech analytics

EXCLUDE only if the study is CLEARLY about:
- Pure medical imaging, genomics, laboratory tests with no communication component
- Animal or in-vitro studies
- Consumer entertainment apps with no healthcare relevance
- Engineering/signal processing with no clinical application
- Administrative hospital management with no patient communication aspect

DEFAULT RULE: When uncertain, choose "uncertain" — never exclude something that
MIGHT be relevant. It is much better to over-include than to miss a relevant study.

Respond ONLY with valid JSON (no markdown, no explanation outside JSON):
{"decision": "include|exclude|uncertain", "confidence": "high|medium|low", "reason": "one sentence in English"}
"""

# ── Parser RIS simplificado ───────────────────────────────────────────────────

def parse_ris(path):
    records = []
    with open(path, encoding='utf-8', errors='replace') as f:
        content = f.read()
    for raw in re.split(r'\nER\s*-[^\n]*', content):
        raw = raw.strip()
        if not raw:
            continue
        rec = {'title': '', 'authors': [], 'year': '', 'journal': '',
               'doi': '', 'pmid': '', 'abstract': '', 'keywords': ''}
        ab_parts = []
        for line in raw.split('\n'):
            m = re.match(r'^([A-Z][A-Z0-9])\s{1,3}-\s*(.*)', line)
            if not m:
                continue
            tag, val = m.group(1), m.group(2).strip()
            if   tag in ('TI','T1') and not rec['title']:  rec['title']   = val
            elif tag in ('AU','A1'):                        rec['authors'].append(val)
            elif tag in ('PY','Y1'):
                m2 = re.match(r'(\d{4})', val)
                if m2: rec['year'] = m2.group(1)
            elif tag in ('T2','JO','JF') and not rec['journal']: rec['journal'] = val
            elif tag in ('DO','DOI'):                       rec['doi']     = val.lower().strip()
            elif tag == 'AN' and re.match(r'^\d+$', val):  rec['pmid']    = val
            elif tag in ('AB','N2'):                        ab_parts.append(val)
            elif tag in ('KW','DE'):
                rec['keywords'] += ('; ' if rec['keywords'] else '') + val
        rec['abstract'] = ' '.join(ab_parts)
        rec['author_str'] = '; '.join(rec['authors'][:3]) + (' et al.' if len(rec['authors']) > 3 else '')
        uid = rec['doi'] or rec['pmid'] or rec['title'][:80].lower()
        rec['uid'] = uid
        if rec['title'] or rec['doi']:
            records.append(rec)
    return records

# ── Ollama ────────────────────────────────────────────────────────────────────

def screen(title, abstract):
    user_content = f"Title: {title}"
    if abstract:
        user_content += f"\nAbstract: {abstract[:1500]}"   # limite para não exceder contexto

    payload = json.dumps({
        "model":   MODEL,
        "stream":  False,
        "format":  "json",
        "options": {"temperature": 0.1},
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user",   "content": user_content},
        ]
    }).encode('utf-8')

    req = urllib.request.Request(
        OLLAMA_URL,
        data    = payload,
        headers = {"Content-Type": "application/json"},
        method  = "POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            data = json.loads(resp.read().decode('utf-8'))
            text = data['message']['content'].strip()
            # Garantir JSON válido mesmo se o modelo adicionou markdown
            text = re.sub(r'^```json\s*', '', text)
            text = re.sub(r'\s*```$',     '', text)
            result = json.loads(text)
            decision   = result.get('decision',   'uncertain').lower()
            confidence = result.get('confidence', 'low').lower()
            reason     = result.get('reason',     '')
            if decision not in ('include', 'exclude', 'uncertain'):
                decision = 'uncertain'
            return decision, confidence, reason
    except (urllib.error.URLError, json.JSONDecodeError, KeyError) as e:
        return 'uncertain', 'low', f'ERROR: {e}'

# ── CSV helpers ───────────────────────────────────────────────────────────────

CSV_FIELDS = [
    'id', 'decision', 'confidence', 'reason',
    'title', 'author_str', 'year', 'journal',
    'doi', 'pmid', 'has_abstract', 'source',
]

def load_done(csv_path):
    done = {}
    if not os.path.exists(csv_path):
        return done
    with open(csv_path, encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f):
            uid = row.get('doi') or row.get('pmid') or row.get('title','')[:80].lower()
            done[uid] = row
    return done

def stats(csv_path):
    if not os.path.exists(csv_path):
        print("Nenhum resultado ainda.")
        return
    counts = {'include': 0, 'exclude': 0, 'uncertain': 0}
    total = 0
    with open(csv_path, encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f):
            d = row.get('decision','').lower()
            counts[d] = counts.get(d, 0) + 1
            total += 1
    print(f"\n{'='*40}")
    print(f"Total processado : {total}")
    print(f"  ✅ incluir      : {counts['include']:4d}  ({counts['include']/total*100:.1f}%)" if total else "")
    print(f"  ❌ excluir      : {counts['exclude']:4d}  ({counts['exclude']/total*100:.1f}%)" if total else "")
    print(f"  🔶 incerto      : {counts['uncertain']:4d}  ({counts['uncertain']/total*100:.1f}%)" if total else "")
    print(f"{'='*40}\n")

# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--limit', type=int, default=0, help='Processar apenas N registros novos')
    parser.add_argument('--stats', action='store_true',  help='Mostrar estatísticas e sair')
    args = parser.parse_args()

    if args.stats:
        stats(OUTPUT_CSV)
        return

    print(f"Carregando {MERGED_RIS} ...")
    records = parse_ris(MERGED_RIS)
    print(f"Total de registros: {len(records)}")

    done = load_done(OUTPUT_CSV)
    print(f"Já processados   : {len(done)}")

    to_do = [r for r in records if r['uid'] not in done]
    if args.limit:
        to_do = to_do[:args.limit]
    print(f"A processar agora: {len(to_do)}")
    if not to_do:
        print("Nada a fazer. Use --stats para ver os resultados.")
        stats(OUTPUT_CSV)
        return

    # Abre CSV em modo append
    file_exists = os.path.exists(OUTPUT_CSV)
    csvfile = open(OUTPUT_CSV, 'a', encoding='utf-8', newline='')
    writer  = csv.DictWriter(csvfile, fieldnames=CSV_FIELDS)
    if not file_exists:
        writer.writeheader()

    counts = {'include': 0, 'exclude': 0, 'uncertain': 0}

    try:
        for i, rec in enumerate(to_do, 1):
            decision, confidence, reason = screen(rec['title'], rec['abstract'])
            counts[decision] = counts.get(decision, 0) + 1

            writer.writerow({
                'id':           len(done) + i,
                'decision':     decision,
                'confidence':   confidence,
                'reason':       reason,
                'title':        rec['title'],
                'author_str':   rec['author_str'],
                'year':         rec['year'],
                'journal':      rec['journal'],
                'doi':          rec['doi'],
                'pmid':         rec['pmid'],
                'has_abstract': 'yes' if rec['abstract'] else 'no',
                'source':       rec.get('source', ''),
            })
            csvfile.flush()

            symbol = {'include': '✅', 'exclude': '❌', 'uncertain': '🔶'}.get(decision, '?')
            pct    = i / len(to_do) * 100
            print(f"[{i:4d}/{len(to_do)} {pct:5.1f}%] {symbol} {confidence:6s} | {rec['title'][:70]}")

            time.sleep(DELAY)
    except KeyboardInterrupt:
        print("\n\nInterrompido. Retome rodando o script novamente.")
    finally:
        csvfile.close()

    print(f"\nConcluído: {OUTPUT_CSV}")
    stats(OUTPUT_CSV)

if __name__ == '__main__':
    main()
