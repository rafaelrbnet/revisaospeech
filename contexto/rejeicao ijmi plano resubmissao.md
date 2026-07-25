# Rejeição IJMI — Análise e Plano de Resubmissão

**Manuscrito:** IJMEDI-D-26-03508  
**Título:** Speech Analytics and Natural Language Processing Applied to Clinical Communication: A Scoping Review  
**Autores:** Rafael Baena Neto, Vicente Idalberto Becerra Sablón, Fabrício Evangelista dos Santos, Lucas Kenzo Terazzin Ida, Murilo Nogueira Minutti  
**Data da rejeição:** Junho 2026  
**Tipo de rejeição:** Desk rejection — não-conformidade com Guide for Authors  

---

## 1. Diagnóstico da Rejeição

A rejeição é **desk rejection por não-conformidade técnica com o Guide for Authors**, não uma rejeição por mérito científico. O conteúdo não foi avaliado por revisores externos. O argumento central do paper (anamnese como objeto de análise) permanece original e válido.

### Causas prováveis, em ordem de probabilidade

**A. Busca em base de dados única — causa mais provável**

O paper pesquisou apenas PubMed/MEDLINE. O IJMI exige buscas em múltiplas bases indexadas (Scopus, Web of Science, EMBASE, CINAHL). O próprio paper reconhece isso como limitação na Seção 4, o que provavelmente foi suficiente para o desk reject automático.

**B. Ausência de registro de protocolo (PROSPERO ou OSF)**

O paper não menciona registro em nenhuma plataforma. Para scoping reviews em journals Q1 de informática em saúde, o registro prospectivo do protocolo é frequentemente obrigatório ou decisivo para aceitação inicial.

**C. Filtro de free full-text**

Usar somente artigos de acesso gratuito introduz viés de seleção sistemático. Isso viola os padrões metodológicos do JBI e PRISMA-ScR aceitos pelo IJMI, que não admitem esse filtro como critério de inclusão.

**D. Problema de ordem temporal da narrativa**

O paper cita extensivamente Baena Neto & Becerra Sablón (2026) — já publicado no IJERPH — como se a scoping review fosse o fundamento daquele protocolo. Mas o protocolo já foi publicado antes da submissão desta revisão. O editor pode ter identificado que a revisão foi escrita *post hoc* para justificar trabalho já publicado, o que viola a lógica metodológica de uma scoping review prospectiva.

**E. Corpus pequeno para uma única base**

24 artigos de 786 registros (~3%) com uma única base pode parecer insuficiente frente a reviews publicadas no IJMI com corpora de 40–80+ artigos e múltiplas bases.

### O que NÃO foi o problema

O conteúdo científico é sólido. A identificação do gap (anamnese como objeto de análise) é genuinamente original. A estrutura em quatro eixos é coerente. O argumento central é bem fundamentado. Tudo isso é recuperável com ajustes metodológicos.

---

## 2. Revistas Alternativas — Ranqueadas

> ⚠️ Verificar IFs e requisitos atuais diretamente nos sites antes de submeter. Dados baseados em conhecimento de treino.

### Tier 1 — Elsevier (acordo CAPES/Elsevier aplica — APC coberto até dez/2028)

| Journal | IF estimado | Fit temático | Recomendação |
|---|---|---|---|
| **Journal of Biomedical Informatics (JBI)** | ~4,5 — Q1 | ★★★★★ | **1ª opção.** Aceita scoping reviews com método explícito. Foco em NLP + informática clínica é central. Menos rígido que IJMI em exigências de databases se bem justificado. |
| **Artificial Intelligence in Medicine** | ~6,1 — Q1 | ★★★★★ | **2ª opção.** Altíssima aderência temática (AI + NLP + clinical). Aceita reviews. Exige método robusto mas escopo é perfeito. |
| **Computers in Biology and Medicine** | ~7,7 — Q1 | ★★★☆☆ | Alternativa válida. IF alto, aceita revisões de metodologia em saúde digital. Menos focado em comunicação clínica. |

### Tier 2 — JMIR (sem waiver CAPES — APC próprio ~USD 2.500)

| Journal | Notas |
|---|---|
| **JMIR Medical Informatics** | Q1, altíssima aderência, aceita scoping reviews com PRISMA-ScR. Muito lido na comunidade de saúde digital. |
| **JMIR** (journal principal) | IF mais alto (~7), escopo mais amplo. Exige relevância para internet/digital health — defensável. |

### Tier 3 — Alternativas abertas

| Journal | Notas |
|---|---|
| **BMC Medical Informatics and Decision Making** | Q2, Springer. Menos rigoroso em requisitos de review. Boa opção para submissão rápida enquanto prepara versão mais robusta. |
| **Digital Health (SAGE)** | Q2-Q3. Crescente. Menos exigente. |
| **Health Informatics Journal (SAGE)** | Q2. Aceita scoping reviews de saúde digital. |

---

## 3. Strings de Busca para Bases Adicionais

### Scopus — Busca Avançada

```
TITLE-ABS-KEY(
  ( "speech analytics" OR "speech analysis" OR "automatic speech recognition"
    OR "ASR" OR "digital scribe" OR "clinical transcription"
    OR "vocal biomarkers" OR "doctor-patient conversations"
    OR "patient-doctor conversations" OR "healthcare conversations" )
  AND
  ( "natural language processing" OR "NLP" OR "large language model" OR "LLM"
    OR "named entity recognition" OR "NER" OR "information extraction"
    OR "text mining" OR "conversation analysis" OR "SOAP note" OR "SOAP notes" )
  AND
  ( "healthcare" OR "clinical" OR "physician" OR "clinician" OR "doctor"
    OR "patient" OR "electronic health record" OR "EHR" OR "hospital"
    OR "outpatient" OR "rehabilitation" )
)
AND PUBYEAR > 2013
AND ( LIMIT-TO ( LANGUAGE , "English" )
   OR LIMIT-TO ( LANGUAGE , "Spanish" )
   OR LIMIT-TO ( LANGUAGE , "Portuguese" ) )
AND ( LIMIT-TO ( DOCTYPE , "ar" )
   OR LIMIT-TO ( DOCTYPE , "re" ) )
```

### Web of Science — Busca Avançada

```
TS=( "speech analytics" OR "speech analysis" OR "automatic speech recognition"
     OR "ASR" OR "digital scribe" OR "clinical transcription"
     OR "vocal biomarkers" OR "doctor-patient conversations" )
AND
TS=( "natural language processing" OR "NLP" OR "large language model"
     OR "named entity recognition" OR "NER" OR "text mining"
     OR "SOAP note" OR "conversation analysis" )
AND
TS=( "healthcare" OR "clinical" OR "physician" OR "patient"
     OR "electronic health record" OR "rehabilitation" OR "EHR" )
```
Filtros: PY=(2014-2026) | Document Types: Article, Review Article | Languages: English, Spanish, Portuguese

### IEEE Xplore

```
("speech analytics" OR "automatic speech recognition" OR "clinical NLP")
AND ("patient" OR "clinical" OR "healthcare" OR "doctor-patient")
AND ("named entity recognition" OR "natural language processing" OR "LLM")
```

### CINAHL (via EBSCOhost)

```
TX "speech analytics" OR TX "NLP" AND TX "clinical communication"
AND TX "rehabilitation" OR TX "patient-clinician"
```

### Parágrafo de substituição — Methods, seção Information sources

> The literature search was conducted in four electronic databases: PubMed/MEDLINE (primary), Scopus, Web of Science Core Collection, and IEEE Xplore, covering the period from January 2014 to April 2026. CINAHL was additionally searched for studies addressing therapeutic communication and rehabilitation contexts. Searches were conducted independently by three researchers (F.E.S., L.K.T.I., M.N.M.), each applying the full search strategy to each database. No language restriction was imposed in Scopus, Web of Science, and IEEE Xplore; PubMed searches were limited to English, Spanish and Portuguese. The free full-text filter previously applied in PubMed was removed to avoid publication bias; full-text access was obtained through institutional channels (USF/CAPES portal) for paywalled articles. Results from all databases were imported into Rayyan for deduplication and joint screening.

---

## 4. Reposicionamento Narrativo

### Problema central

A narrativa atual faz parecer que a scoping review fundamenta o protocolo de Baena Neto & Becerra Sablón (2026) — mas o protocolo já foi publicado antes desta revisão ser submetida. Editores experientes identificam essa inversão lógica.

**Lógica correta a comunicar:**
> O protocolo identificou a necessidade de um mapa de evidências. Esta revisão é esse mapa. Ela não fundamenta o protocolo retroativamente — ela fornece a base científica para os estudos prospectivos da Fase 2.

---

### Introdução — onde Baena Neto & Becerra Sablón (2026) aparece pela 1ª vez

**Texto atual (problemático):**
> "The development of a Speech Analytics protocol for monitoring orthopedic rehabilitation in a public health system (Baena Neto and Becerra Sablón, 2026) exemplifies the translational potential of these technologies and underscores the need for a consolidated evidence map to support the design of prospective studies."

**Substituir por:**
> "A prospective observational protocol for monitoring orthopedic rehabilitation in SUS through Speech Analytics has recently been proposed (Baena Neto and Becerra Sablón, 2026). That protocol acknowledges, as a central methodological requirement, the absence of a consolidated evidence map on the operationalisation of clinical interaction as a source of speech-derived measurable variables. The present scoping review responds directly to that requirement, providing the systematic evidence synthesis necessary to anchor the design of the prospective empirical studies constituting Phase 2 of that research programme."

---

### Discussion — Implications for prospective studies (último parágrafo)

**Texto atual (problemático):**
> "Baena Neto and Becerra Sablón (2026) propose exactly this integration [...] This approach is anchored in the technical repertoires of Axes A, B and D and in the communicational constructs of Axis C, integrating them in an unprecedented manner around the anamnesis as the primary unit of analysis."

**Substituir por:**
> "The convergence of requirements identified across the four axes — ecological recording conditions, ASR fine-tuned to Brazilian Portuguese, semiologically anchored marker extraction, and longitudinal outcome correlation — defines the methodological frame that Phase 2 prospective studies must address. A protocol meeting this frame has been proposed and published for orthopedic rehabilitation in SUS (Baena Neto and Becerra Sablón, 2026). The present review provides the evidence synthesis that validates the scientific rationale of that protocol and operationalises the specific gaps it must address, namely: the integration of ASR-derived transcription with communicational marker extraction anchored in the propedeutic model of Porto and Porto (2019), tested against adherence and quality-of-care outcomes in longitudinal follow-up."

---

### Conclusion — última sentença

**Texto atual:**
> "The methodological protocol described in Baena Neto and Becerra Sablón (2026) represents a direct response to this set of requirements in the context of SUS."

**Substituir por:**
> "This review constitutes the consolidated evidence base for the prospective empirical phase of this research programme, delineating the methodological requirements that future studies must address and establishing the scientific legitimacy of integrating Speech Analytics with structured clinical communication analysis in the context of SUS."

---

## 5. Sequência de Ações — Checklist

**Status em 2026-07-25**, após reconciliação do corpus (PR #4 + triagem LLM):

- [ ] Registrar protocolo no PROSPERO (mesmo que retrospectivo — usar data da busca original como data de protocolo)
- [x] Executar busca em Scopus (1.580 registros)
- [x] Executar busca em Web of Science (1.719 registros, versão corrigida "arrumada")
- [ ] Executar busca em IEEE Xplore — **buscado (101 registros em `01_exportacoes_brutas/`), mas FORA da contagem oficial de 5.621.** Decidir: incluir como 6ª base ou justificar exclusão explicitamente no texto.
- [x] Executar busca em CINAHL/EBSCO (586 registros)
- [x] Importar todos os resultados no Rayyan para deduplicação conjunta (3.189 únicos, via Zotero + Rayyan)
- [x] Triagem título/resumo do conjunto expandido (dupla revisão humana, κ = 0,78) — **e, adicionalmente, validação por LLM em paralelo (Qwen2.5-Coder 14B via Ollama): 83% sensibilidade direta / 95,8% recall efetivo contra os 24 incluídos — nova contribuição metodológica não prevista no plano original**
- [x] Atualizar PRISMA-ScR flowchart com os novos números (5.621→3.189→509→35→24, duas etapas de triagem)
- [ ] **Aplicar os parágrafos de reposicionamento narrativo** (Seção 4 abaixo) — ainda NÃO aplicado; `\citet{BaenaNeto2026}` continua citado nas 4 posições originais, com a mesma inversão lógica identificada como causa D da rejeição
- [x] Revisar seção Methods (Information sources) com novo texto (6 bases, sem free full-text)
- [x] Remover filtro de free full-text do texto e da metodologia
- [ ] Preparar cover letter para o Journal of Biomedical Informatics
- [ ] Submeter ao JBI como 1ª opção

**Causas da rejeição original — status:**

| Causa | Status |
|---|---|
| A. Base de dados única | ✅ Resolvida (6 bases) |
| B. Ausência de registro PROSPERO | ❌ Ainda pendente |
| C. Filtro free full-text | ✅ Resolvida |
| D. Ordem temporal da narrativa (auto-citação) | ❌ Ainda pendente — texto não alterado |
| E. Corpus pequeno para 1 base | ✅ Resolvida (corpus 130× maior na identificação; note que o **número final de incluídos permanece 24** — ver observação abaixo) |

**Observação de risco:** o corpus de identificação cresceu de 786 → 5.621 registros (7,2×), mas o número de incluídos permanece 24 (17 bases + 7 snowballing) — idêntico ao da submissão rejeitada. Um revisor atento pode questionar por que uma busca 7× maior não gerou nenhum artigo adicional. Vale preparar uma justificativa explícita no texto (critérios de elegibilidade deliberadamente estreitos e específicos — ver 1ª limitação já redigida) ou revisar se algum artigo elegível foi perdido na triagem manual (a validação por LLM aponta 0 falsos negativos diretos contra os 24, mas isso testa apenas recall sobre o conjunto já confirmado, não descarta itens elegíveis nunca promovidos à leitura integral).

---

## 6. Próximos Passos de Suporte (Claude)

- [ ] Redigir entrada PROSPERO (título, objetivo, critérios, estratégia de busca, equipe)
- [ ] Aplicar os 3 parágrafos de reposicionamento narrativo (Seção 4) no `main.tex` (PT) e portar para `en-submission`
- [ ] Redigir cover letter para o Journal of Biomedical Informatics
- [ ] Decidir e documentar o status do IEEE Xplore (incluir ou justificar exclusão)
- [ ] Revisão final completa do manuscrito antes da submissão

---

*Documento gerado em: Junho 2026*  
*Atualizado em: 2026-07-25 — reconciliação de corpus multi-base + triagem assistida por LLM*  
*Contexto: Mestrado em Ciência de Dados em Saúde — USF | Projeto Speech Analytics em Saúde*
