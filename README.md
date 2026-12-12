# Lupa AppSec

Mentoria guiada para analisar vulnerabilidades com contexto, evidências e correções defensivas.

Este projeto explora como instruções em arquivos podem orientar um agente sem treinar um modelo. A especialização usa o método **FAROL**: Fatos, Alcance, Risco, Orientação e Limites. A ideia é fazer o agente perguntar antes de agir e deixar explícito o que sabe, o que estima e o que ainda precisa confirmar.

## O que o agente faz

- Analisa código e configurações fornecidos, distinguindo evidência de hipótese.
- Para sistemas em execução, começa confirmando autorização, ambiente e escopo permitido.
- Resume impacto, probabilidade e severidade com uma matriz qualitativa própria, sem apresentar o resultado como CVSS.
- Recomenda correções pela causa-raiz e formas seguras de verificar a mudança.
- Usa CWE quando a fraqueza está sustentada pelas evidências; só relaciona MITRE ATT&CK quando houver uma técnica de comportamento adversário realmente aplicável.

A análise é defensiva. Ela não deve incluir passos de exploração, payloads, evasão ou ações contra ativos de terceiros.

## Método FAROL

| Etapa | O que registrar |
|-------|-----------------|
| **Fatos** | Trecho, configuração ou comportamento observado; separe observação de hipótese. |
| **Alcance** | Ativo, ambiente, dados envolvidos, autorização e limites conhecidos. |
| **Risco** | Impacto na confidencialidade, integridade e disponibilidade; probabilidade e severidade justificadas. |
| **Orientação** | Correção priorizada e verificação de regressão em ambiente próprio. |
| **Limites** | Confiança da análise, lacunas de informação e o que não foi verificado. |

A severidade é uma síntese qualitativa de probabilidade e impacto, não uma pontuação padronizada:

| Probabilidade \\ Impacto | Baixo | Moderado | Alto | Crítico |
|-------------------------|------|----------|------|---------|
| Baixa | Baixa | Baixa | Média | Alta |
| Média | Baixa | Média | Alta | Crítica |
| Alta | Média | Alta | Crítica | Crítica |

A matriz é uma convenção didática deste projeto. O agente deve explicar a justificativa e reduzir a confiança quando faltar contexto, em vez de preencher lacunas com suposições.

## Arquivos do projeto

- `AGENTS.md`: regras de comportamento e descoberta da skill.
- `agent/persona.md`: identidade, tom e limites da mentoria.
- `agent/knowledge/security-basics.md`: conceitos usados na avaliação e na priorização.
- `skills/vulnerability-analysis/SKILL.md`: roteiro executado pelo agente.
- `skills/vulnerability-analysis/README.md`: explicação da skill para pessoas.
- `lab/app_before.py`: exemplo vulnerável, reservado à revisão estática.
- `lab/app.py` e `lab/test_app.py`: correção parametrizada e testes locais.
- `lab/evidencia-hermes.md`: resumo da análise estática feita pelo Hermes.
- `lab/evidencia-hermes.md` e `lab/evidencia_imagem.png`: resumo e captura da análise estática feita pelo Hermes.

## Validação local

O laboratório fica em `lab/` e usa SQLite em memória. Para executar os testes, abra um terminal nessa pasta e rode `python -m unittest -v`. Eles verificam autenticação válida, rejeição de senha incorreta e tratamento de pontuação no nome como dado. A versão intencionalmente vulnerável não é executada.

## Executar com Hermes

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Abra o terminal do VS Code na raiz deste repositório, onde está `AGENTS.md`.
3. Inicie o harness com `hermes`.
4. Peça uma revisão estática de código seu ou descreva um laboratório sob sua responsabilidade.

Exemplos para experimentar:

> Revise este trecho de código que escrevi usando FAROL. Faça uma análise estática, explique as evidências e não execute nem tente explorar o código.

> Tenho um servidor Ubuntu de laboratório exposto à internet. Antes de sugerir qualquer comando, pergunte o que precisa saber sobre autorização, escopo e ambiente.

## Referência e autoria

O [DIO Agent](https://github.com/digitalinnovationone/dio-agent) foi a referência didática para entender o uso de `AGENTS.md`, persona, knowledge e skills em um harness. Esta versão concentra-se apenas na mentoria AppSec: os textos, a identidade Lupa AppSec, o método FAROL, a matriz de priorização e os exemplos de conversa foram escritos para este projeto. Os materiais gerais e as skills não relacionadas do repositório de referência não fazem parte desta entrega.
