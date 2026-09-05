# Perguntas de pesquisa — guia para extração por artigo

Para a reunião da equipe. Duas camadas: (1) as perguntas de pesquisa **formais**
da revisão (já estão no manuscrito, `main.tex`, Métodos → "Perguntas de
pesquisa"), que definem o que o artigo como um todo precisa responder; (2) um
roteiro **prático** de perguntas para aplicar a cada estudo do corpus durante
a extração — é a parte que estava faltando e que gerou a dúvida.

## 1. Perguntas formais da revisão (já fixadas no manuscrito)

- **Q1:** Quais abordagens de *Speech Analytics* têm sido aplicadas à
  comunicação clínica nos últimos anos?
- **Q2:** Quais métodos de NLP e ASR são utilizados para transcrição e
  análise automatizada de consultas clínicas?
- **Q3:** Quais marcadores comunicacionais e comportamentais foram
  identificados ou propostos na interação profissional-paciente?
- **Q4:** Quais são os desafios técnicos, éticos e metodológicos para a
  análise automatizada da comunicação clínica?

Essas quatro já eram suficientes para uma revisão de escopo. Com a virada
para revisão sistemática + meta-análise, duas perguntas novas entraram:

- **Q5 (nova):** A maturidade técnica de IA clínica (NLP/ASR) relatada
  narrativamente pela literatura se sustenta quando os estudos são
  agrupados estatisticamente (meta-análise), ou é uma impressão que a
  agregação desfaz?
- **Q6 (nova):** O desempenho de IA clínica (em especial ASR) é uniforme
  entre populações de pacientes, ou varia de forma clinicamente relevante
  — inclusive por raça/etnia — conforme o contexto de uso?

(Resposta já obtida para Q5/Q6 com os dados atuais: NLP clínico agrupa bem
— F1 = 88,9% — mas ASR não é uniforme — WER varia de 9,5% a 76% — e há
evidência de disparidade racial em um dos estudos. Isso pode mudar se mais
estudos entrarem no corpus.)

## 2. Roteiro prático — o que responder ao ler CADA artigo do corpus

Use este checklist para qualquer um dos 32 estudos (S01–S32), independente
do eixo. Preencher isso é o que alimenta a Tabela de Características e a
síntese narrativa.

1. **Desenho do estudo** — revisão sistemática, revisão de escopo, estudo
   empírico, meta-análise, framework/proposta técnica, preprint, relatório?
2. **Tecnologia/método** — qual modelo, arquitetura ou instrumento é usado
   (ex.: BERT, Whisper, escala DPCQ, análise de conversa)?
3. **Contexto clínico e população** — que tipo de encontro (consulta,
   internação, teleconsulta, psicoterapia...) e que população (geral,
   pediátrica, saúde domiciliar, minorias étnicas...)?
4. **Principal achado/desfecho** — o que o estudo mediu e qual foi o
   resultado central (em número, se houver)?
5. **A fala é tratada como MEIO ou OBJETO?** — esta é a pergunta central
   da revisão inteira: o estudo usa a fala só como insumo para gerar
   documentação/detectar algo (MEIO), ou analisa a própria interação
   comunicacional como objeto de estudo (OBJETO)? A tese da revisão é que
   quase nenhum estudo faz a segunda coisa.
6. **Limitação que o próprio estudo reconhece** — útil para a síntese
   crítica por eixo.

## 3. Roteiro adicional — SÓ para estudos candidatos à meta-análise (Eixos A e B)

Além do checklist acima, para qualquer estudo que reporte F1 (NER, Eixo A)
ou WER (ASR, Eixo B), preencher também:

7. **Valor exato da métrica** — não vale "F1 acima de 0,8" ou "WER baixo";
   precisa do número exato reportado no texto/tabela do artigo.
8. **N (denominador)** — quantas instâncias/entidades/sentenças/documentos
   (F1) ou quantas palavras/turnos/arquivos de áudio (WER) foram avaliados?
   Anotar a **unidade exata** — isso importa muito (ver Limitações do
   manuscrito sobre heterogeneidade de unidade).
9. **É estudo primário ou é ele mesmo uma revisão/agregação?** — se for
   revisão sistemática, overview de shared-task, ou meta-análise, **não
   pode entrar no pooling** (contaria estudos duplicados). Só estudos
   primários (um único sistema avaliado por um único grupo) servem.
10. **Corpus real ou simulado?** — conversas clínicas reais gravadas, ou
    dataset simulado/atores?
11. **Há subgrupo por população (raça, idioma, sotaque, contexto)?** —
    se sim, sinalizar imediatamente: é o tipo de achado que já mudou a
    Discussion do artigo uma vez (Washington2024/disparidade racial) e
    pode mudar de novo.

## 4. Divisão por eixo (conforme já consta nos comentários do `main.tex`)

- **Eixo A** (NLP clínico / extração de entidades) — responsável: Murilo
- **Eixo B** (documentação automatizada / ASR) — responsável: Fabrício
- **Eixo C** (comunicação médico-paciente) — responsável: Lucas
- **Eixo D** (biomarcadores vocais / multimodal) — responsável: Fabrício

Os Eixos A e B agora têm uma segunda camada de trabalho (a extração dos
itens 7–11 acima, para meta-análise), além da leitura crítica normal.

## 5. Para a próxima reunião

Sugestão de pauta, a partir da dúvida do aluno:
- Cada aluno traz, para os estudos do seu eixo, o checklist da Seção 2
  preenchido (mesmo que em rascunho).
- Para Eixos A/B, trazer também a Seção 3 preenchida quando aplicável.
- Discutir em grupo: dos estudos com valor de F1/WER exato, quais
  parecem primários de verdade vs. revisões/agregações (Seção 3, item 9)
  — essa é a decisão mais fácil de errar.
