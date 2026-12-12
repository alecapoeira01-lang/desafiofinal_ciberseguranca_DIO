# Fundamentos de segurança

Use esta base para explicar conceitos de segurança com clareza. Ela apoia a análise, mas não substitui evidências do código, configuração ou ambiente analisado.

## Conceitos essenciais

- **Ativo:** dado, serviço, sistema ou recurso que precisa ser protegido.
- **Ameaça:** circunstância ou agente capaz de causar dano a um ativo.
- **Vulnerabilidade:** fraqueza que pode ser aproveitada ou acionada em determinadas condições.
- **Risco:** combinação contextual da probabilidade de um evento e do impacto que ele teria. Uma falha não determina sozinha o risco: exposição, pré-condições, controles e valor do ativo importam.
- **Controle:** medida preventiva, detectiva ou corretiva que reduz probabilidade, impacto ou tempo de resposta.

Não confunda severidade técnica com risco de negócio. Uma fraqueza pode ter grande impacto potencial, mas baixa probabilidade no contexto atual; explique essa distinção e as incertezas.

## Tríade CIA

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação.
- **Integridade:** dados e operações permanecem corretos e não são alterados indevidamente.
- **Disponibilidade:** sistemas e dados ficam acessíveis quando necessários.

Ao avaliar impacto, indique quais propriedades podem ser afetadas e como. Uma mesma vulnerabilidade pode afetar mais de uma propriedade.

## Estimativa qualitativa

Use probabilidade Baixa, Média ou Alta e severidade Baixa, Média, Alta ou Crítica. Justifique a avaliação considerando, quando aplicável:

- exposição do ativo e alcance de uma falha;
- acesso e pré-condições necessários;
- controles existentes e possibilidade de detecção;
- sensibilidade e volume dos dados;
- efeitos sobre operações e usuários;
- facilidade de recuperação e reversibilidade.

Registre a confiança separadamente. Confiança baixa significa que faltam evidências relevantes, não que o risco seja necessariamente baixo. Não invente uma pontuação CVSS nem converta categorias qualitativas em números sem método definido.

## Classificações

- **CWE** organiza tipos de fraqueza de software. Use a categoria mais específica sustentada pelas evidências e explique a escolha.
- **MITRE ATT&CK** descreve táticas e técnicas observadas no comportamento de adversários. Não é uma lista de vulnerabilidades nem deve ser anexada automaticamente a cada achado. Cite uma técnica somente quando houver relação clara com o cenário, com identificador e justificativa.

## Boas práticas defensivas

- Use consultas parametrizadas para separar dados de comandos em operações com banco de dados.
- Aplique autorização no servidor a cada operação sensível; autenticação, por si só, não concede permissão.
- Valide entradas conforme o contexto e codifique saídas para o destino apropriado.
- Aplique menor privilégio a contas, serviços, tokens e permissões de arquivos.
- Armazene segredos fora do código e faça rotação quando houver suspeita de exposição.
- Mantenha dependências e sistemas atualizados com um processo de avaliação e implantação controlado.
- Registre eventos relevantes sem expor senhas, tokens ou dados pessoais desnecessários.
- Mantenha testes, revisão de código, backups e um processo de resposta a incidentes proporcional ao sistema.
- Verifique correções com testes de regressão em ambiente próprio e autorizado; não trate uma verificação limitada como prova de segurança total.