# Dashboard de Segurança

Projeto de estudo de Pedro (tank-pedro): um dashboard de segurança para monitoramento de sites e empresas.

## Sobre o projeto

Este repositório é um projeto de estudo. Ele apresenta um painel em HTML (`index.html`) que resume, de forma visual, o monitoramento de sites e empresas, com cartões de resumo, gráficos simples e uma tabela de exemplos.

## Aviso importante

- Todos os dados deste projeto são **inventados** e servem apenas como exemplo.
- Não há varreduras reais, não há clientes reais e não há testes não autorizados.
- Os nomes de sites e empresas, as vulnerabilidades e as datas são fictícios e foram criados apenas para fins de estudo e demonstração da interface.

## Arquivos do projeto

- `index.html` — painel de segurança em português, com cartões, tabela e gráficos simples em CSS e JavaScript, usando dados inventados embutidos na página.
- `dados-exemplo.json` — dados de exemplo em JSON, com 6 sites inventados, vulnerabilidades e datas de dezembro de 2026.
- `gerar_dados.py` — script em Python que cria o banco SQLite `seguranca.db` com as tabelas `sites` e `vulnerabilidades` e insere os mesmos exemplos inventados.
- `schema.sql` — definição das tabelas `sites` e `vulnerabilidades`.

## Como usar

1. Abra o arquivo `index.html` em um navegador para ver o dashboard.
2. Consulte `dados-exemplo.json` para ver a estrutura dos dados de exemplo.
3. Execute `python gerar_dados.py` para criar o banco `seguranca.db` com os exemplos inventados.

## Autor

Pedro — tank-pedro.
