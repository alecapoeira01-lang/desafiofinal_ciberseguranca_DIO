# Caderno de segurança da Lupa

Esta base ajuda a explicar os termos usados pelo método FAROL. A classificação final depende do sistema e das evidências; definições isoladas não confirmam um achado.

## Vocabulário de análise

- **Ativo:** informação, serviço ou recurso cujo funcionamento ou proteção importa para alguém.
- **Ameaça:** evento ou agente capaz de causar dano ao ativo.
- **Vulnerabilidade:** condição técnica que pode permitir um resultado indesejado quando certas condições estão presentes.
- **Risco:** possibilidade contextual de dano, considerada junto com a probabilidade e a consequência. Exposição, controles, acesso e valor dos dados alteram essa avaliação.
- **Controle:** medida que evita, detecta, limita ou ajuda a recuperar de um evento.

Uma vulnerabilidade não define sozinha a prioridade. Separe a gravidade potencial da chance observada no ambiente e diga quais informações poderiam mudar a conclusão.

## Confidencialidade, integridade e disponibilidade

- **Confidencialidade:** restringir o acesso à informação a identidades autorizadas.
- **Integridade:** preservar a correção e a origem esperada de dados e operações.
- **Disponibilidade:** manter dados e serviços utilizáveis no momento necessário.

No campo de impacto do FAROL, descreva o efeito concreto em uma ou mais dessas propriedades. Não basta escrever apenas a sigla CIA.

## Evidência e confiança

- **Observado:** aparece diretamente no trecho, configuração ou resultado fornecido.
- **Hipótese:** depende de uma condição ainda não verificada, como a forma de implantação ou uma permissão externa.
- **Desconhecido:** não há dados suficientes para avaliar.

Use confiança alta quando o caminho relevante estiver demonstrado no material; média quando depender de premissas explícitas; baixa quando faltarem contexto ou evidências decisivas. Confiança descreve a qualidade da análise, não a severidade.

## Estimativa usada no projeto

Estime a probabilidade como baixa, média ou alta, considerando exposição, pré-condições de acesso e controles. Estime o impacto como baixo, moderado, alto ou crítico, considerando alcance, sensibilidade dos dados, interrupção e possibilidade de recuperação.

| Probabilidade \\ Impacto | Baixo | Moderado | Alto | Crítico |
|-------------------------|------|----------|------|---------|
| Baixa | Baixa | Baixa | Média | Alta |
| Média | Baixa | Média | Alta | Crítica |
| Alta | Média | Alta | Crítica | Crítica |

Esta matriz é uma régua didática criada para este projeto, não um padrão de mercado nem substituta de CVSS. Registre a razão da escolha e a confiança ao lado do resultado.

## Como usar classificações

- **CWE** identifica classes de fraqueza de software. Consulte o [catálogo CWE](https://cwe.mitre.org/) e use um identificador apenas quando a evidência sustentar a correspondência.
- **MITRE ATT&CK** descreve comportamento e técnicas de adversários. Consulte [ATT&CK](https://attack.mitre.org/) somente quando o cenário realmente envolver uma técnica mapeável. Uma falha de código não é, por si só, uma técnica ATT&CK.

## Princípios de correção

- Prefira eliminar a causa da falha a esconder seu sintoma.
- Separe dados de comandos em operações de banco com interfaces parametrizadas.
- Verifique autorização no servidor e conceda a cada componente apenas as permissões necessárias.
- Trate entradas e saídas conforme o contexto em que serão usadas.
- Mantenha segredos fora do código, limite seu acesso e evite registrá-los em logs.
- Planeje atualização de dependências, revisão de código e testes de regressão.
- Valide em código, testes ou laboratório próprio; uma verificação pontual não prova ausência de outras falhas.