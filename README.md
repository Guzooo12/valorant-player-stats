# Estatísticas de players no jogo Valorant 

Projeto de análise estatística aplicada utilizando dados reais de partidas do jogo Valorant, obtidos por meio de uma API pública.  
O sistema coleta informações de jogadores e transforma dados brutos em estatísticas médias, rankings e comparações de desempenho.

## Objetivo do Projeto

Aplicar conceitos de estatística descritiva em um contexto real, analisando o desempenho de jogadores de Valorant a partir de dados coletados via API.

O projeto tem como foco:
- médias estatísticas
- análise de frequência
- comparação entre jogadores

## Conceitos Estatísticos Utilizados

- Média aritmética  
- Frequência absoluta  
- Moda (agente mais utilizado)  
- Comparação de médias  
- Análise descritiva  

## Funcionalidades

- Busca de partidas de um jogador pelo nome e tag
- Cálculo das médias de:
  - Kills
  - Deaths
  - Assists
- Identificação dos agentes mais utilizados
- Comparação estatística entre dois jogadores
- Tratamento de dados ausentes ou inconsistentes vindos da API

## Tecnologias Utilizadas

- Python 3
- Biblioteca `requests`
- API pública HenrikDev (Valorant)

## Como obter e configurar a chave da API

Este projeto utiliza a API pública do HenrikDev para acessar dados de partidas do Valorant.  
Para executar o projeto corretamente, é necessário gerar uma chave de API gratuita.

### Passo 1 — Criar a chave de API

1. Acesse o dashboard da API:  
   https://api.henrikdev.xyz/dashboard/
2. Faça login (Discord ou GitHub).
3. Gere sua chave de API.
4. Copie a chave gerada.

### Passo 2 — Criar o arquivo `.env`

Na raiz do projeto, crie um arquivo chamado `.env` e adicione:

VALORANT_API_KEY=SUA_CHAVE_DE_API_AQUI

## Estrutura do Projeto

```text
├── main.py
├── api
│   └── valorant_api.py
├── services
│   └── estatisticas.py
├── requirements.txt
└── README.md
```

## Considerações Finais

O desenvolvimento deste projeto foi uma oportunidade de aplicar, de forma prática, conceitos de estatística descritiva em um contexto real. Ao trabalhar com dados extraídos de uma API pública, pude compreender melhor como informações brutas podem ser organizadas, tratadas e transformadas em métricas úteis para análise.

Durante o projeto, aprendi a calcular e interpretar médias estatísticas, identificar padrões por meio da frequência de uso de agentes e comparar o desempenho entre diferentes jogadores. Essas análises me ajudaram a perceber como dados bem estruturados podem fornecer insights relevantes, mesmo em análises simples.

Além do aspecto estatístico, o projeto contribuiu significativamente para o desenvolvimento das minhas habilidades em programação Python, principalmente na modularização do código, separação de responsabilidades e tratamento de dados incompletos ou inconsistentes. O uso de dados reais trouxe desafios importantes, como validação das informações e tratamento de falhas nas requisições, que fizeram parte do processo de aprendizado.

Por fim, este projeto consolidou a relação entre teoria e prática, mostrando como os conceitos estudados em estatística podem ser aplicados em situações reais, além de servir como base para futuras melhorias e análises mais avançadas.
