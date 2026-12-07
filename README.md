# Dashboard de Segurança

Projeto de estudo de Pedro (tank-pedro): um dashboard de segurança para monitoramento de sites e empresas.

## Sobre o projeto

Este repositório é um projeto de estudo. Ele apresenta um painel em HTML (`index.html`) que resume, de forma visual, o monitoramento de sites e empresas, com cartões de resumo, gráficos simples e uma tabela de exemplos.

## Aviso importante

- Todos os dados deste projeto são **inventados** e servem apenas como exemplo, **exceto a seção de CVEs recentes**, que usa dados públicos reais da NVD (veja abaixo).
- Não há varreduras reais, não há clientes reais e não há testes não autorizados.
- Os nomes de sites e empresas, as vulnerabilidades e as datas são fictícios e foram criados apenas para fins de estudo e demonstração da interface.

## Feed de CVEs recentes (fonte pública NVD)

O dashboard inclui uma seção **"CVEs recentes (fonte pública NVD)"**, com dados reais e públicos.

### Última CVE do feed: CVE-2026-139934

A entrada mais recente do feed é a **CVE-2026-139934**, uma vulnerabilidade de autorização incorreta (incorrect authorization) no Microsoft Azure API Management Classic, com severidade **CRITICAL (CVSS 9.8)** e publicada em **03/12/2026** (fonte: NVD/CISA). Ela está sendo **ativamente explorada**.

A CISA incluiu a CVE no catálogo Known Exploited Vulnerabilities em **4 de dezembro de 2026**, com prazo federal de correção em **7 de dezembro de 2026**. A Microsoft identificou o problema em **18 de novembro de 2026** e corrigiu a plataforma em **19 de novembro de 2026**. A correção não invalida as credenciais já expostas — a rotação dessas credenciais é necessária. A CVE também está em destaque na seção de CVEs do `index.html` e é a primeira entrada de `cves-recentes.json`.

### O que é uma CVE?

CVE (Common Vulnerabilities and Exposures) é um identificador público e único para uma vulnerabilidade conhecida de segurança em um software ou sistema — por exemplo, `CVE-2026-144497`. A NVD (National Vulnerability Database) é o banco de dados público do governo dos Estados Unidos que cataloga essas vulnerabilidades, com descrição, severidade e data de publicação.

### De onde vêm os dados?

- Fonte: API pública da NVD — https://services.nvd.nist.gov/rest/json/cves/2.0 (sem chave de API, `resultsPerPage=10`).
- O script `cve_feed.py` busca as CVEs mais recentes e salva o resultado em `cves-recentes.json`, com `id`, `description` (em inglês, como publicada), `severity` e `published`.
- O `index.html` carrega `cves-recentes.json` e exibe o ID, a severidade e a descrição de cada CVE.
- O arquivo atual traz 6 CVEs reais: CVE-2026-139934 (CRITICAL, CVSS 9.8, publicada em 03/12/2026), CVE-2026-144497 (HIGH), CVE-2026-145483 (MEDIUM), CVE-2026-145484 (MEDIUM), CVE-2026-145485 (MEDIUM) e CVE-2026-145486 (MEDIUM), estas últimas publicadas em 05/12/2026.
- Se a API da NVD estiver indisponível, o script mantém uma pequena lista de exemplo, claramente marcada como exemplo.
- Estes são dados públicos (OSINT): **nenhum teste, varredura ou tentativa de exploração foi feita** para obtê-los.

### O restante do dashboard

Todo o restante do dashboard — sites monitorados, empresas, cartões de resumo, gráficos e a tabela de vulnerabilidades — continua usando **dados inventados de exemplo**.

## Arquivos do projeto

- `index.html` — painel de segurança em português, com cartões, tabela e gráficos simples em CSS e JavaScript, usando dados inventados embutidos na página, além da seção de CVEs recentes, que carrega `cves-recentes.json`.
- `cve_feed.py` — script em Python que busca as CVEs mais recentes na API pública da NVD e salva o resultado em `cves-recentes.json`.
- `cves-recentes.json` — 6 CVEs reais e recentes da NVD, com ID, descrição em inglês, severidade e data de publicação. A primeira entrada é a CVE-2026-139934 (CRITICAL, CVSS 9.8).
- `dados-exemplo.json` — dados de exemplo em JSON, com 6 sites inventados, vulnerabilidades e datas de dezembro de 2026.
- `gerar_dados.py` — script em Python que cria o banco SQLite `seguranca.db` com as tabelas `sites` e `vulnerabilidades` e insere os mesmos exemplos inventados.
- `schema.sql` — definição das tabelas `sites` e `vulnerabilidades`.

## Como usar

1. Abra o arquivo `index.html` em um navegador para ver o dashboard.
2. Consulte `dados-exemplo.json` para ver a estrutura dos dados de exemplo.
3. Execute `python gerar_dados.py` para criar o banco `seguranca.db` com os exemplos inventados.
4. Execute `python cve_feed.py` para atualizar `cves-recentes.json` com as CVEs mais recentes da NVD.

## Autor

Pedro — tank-pedro.
