#!/usr/bin/env python3
"""
Testa a sensibilidade do modelo Ollama nos 24 artigos finalmente incluídos
na síntese (triagem manual via Rayyan, F.E.S./M.M., kappa=0.78; PR #4).
Estes DEVEM ser classificados como 'include' (ou, no mínimo, 'uncertain').
Serve como métrica quantitativa da segunda contribuição metodológica
(validação de triagem assistida por LLM vs. decisão humana final).
"""

import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from triagem_ollama import parse_ris, screen

GOLD_RIS = (
    "/Users/rbnet/Library/CloudStorage/Dropbox/Docs/MestradoUSF/"
    "RevisaoSpeech/contexto/bases/03_incluidos_revisao_anterior/"
    "basecitacoes_included_24_Jul11-2026.ris"
)

records = parse_ris(GOLD_RIS)
print(f"Testando {len(records)} artigos conhecidamente incluídos...\n")

ok = falso_neg = incerto = 0
for rec in records:
    decision, confidence, reason = screen(rec['title'], rec['abstract'])
    symbol = {'include': '✅', 'exclude': '❌', 'uncertain': '🔶'}[decision]
    print(f"{symbol} {decision:9s} ({confidence:6s}) | {rec['title'][:65]}")
    if decision == 'include':  ok += 1
    elif decision == 'exclude': falso_neg += 1
    else:                       incerto += 1

total = len(records)
print(f"\n{'='*55}")
print(f"Sensibilidade  : {ok}/{total} ({ok/total*100:.0f}%) corretamente incluídos")
print(f"Falsos negativos: {falso_neg} (PROBLEMA — deviam ser incluídos)")
print(f"Incertos        : {incerto} (aceitável — humano revisa)")
print(f"{'='*55}")
if falso_neg == 0:
    print("✅ Prompt validado — pode rodar a triagem completa.")
else:
    print("⚠️  Ajuste o prompt em triagem_ollama.py antes de continuar.")
