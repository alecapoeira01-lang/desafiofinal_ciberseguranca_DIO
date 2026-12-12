# Laboratório de consulta parametrizada

Este exemplo isolado ajuda a revisar uma falha de construção de SQL e a verificar uma correção. Ele usa apenas SQLite em memória; não inicia servidor, não acessa a rede e não contém uma demonstração de exploração.

## Arquivos

- `app_before.py`: exemplo intencionalmente vulnerável para leitura estática. Não o execute nem o conecte a uma base real.
- `app.py`: correção didática que envia os valores como parâmetros separados da instrução SQL.
- `test_app.py`: testes de comportamento somente para a implementação corrigida.

O teste de pontuação verifica que um apóstrofo pode fazer parte de um nome tratado como dado. Os testes não executam a versão vulnerável, não tentam contornar o login e não provam que uma aplicação completa esteja segura.

## Executar os testes locais

No terminal, a partir desta pasta:

```powershell
python -m unittest -v
```

Os testes usam exclusivamente a biblioteca padrão do Python e um banco temporário em memória. O armazenamento de senhas em texto simples existe apenas para manter este exercício focado em construção de consultas; não é um padrão para produção.

## Revisão com um agente

Abra o repositório na raiz do harness e peça uma análise estática de `lab/app_before.py` pelo método FAROL. Depois compare a orientação com `lab/app.py` e rode os testes acima. Não solicite payloads nem execute o exemplo vulnerável.

## Captura da análise

![Resposta do Hermes à análise estática FAROL do laboratório](evidencia_imagem.png)