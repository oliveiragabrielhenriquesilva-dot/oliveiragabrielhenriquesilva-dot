# Liga 3 Colinas — estudo de caso

## Contexto
A organização de competições de basquete exige consistência entre inscrições, elencos, calendário, classificação, estatísticas e transmissão.

## Modelo conceitual
```mermaid
flowchart LR
 C[Competição] --> E[Equipe]
 E --> L[Elenco]
 C --> J[Jogo]
 J --> M[Mesa digital]
 M --> S[Estatísticas]
 S --> P[Portal e placar]
```

O diagrama representa a organização funcional, não uma auditoria da topologia de produção.

## Desafios trabalhados
- Elegibilidade e presença dos jogadores.
- Separação entre cadastro geral e participação por competição.
- Operação offline e sincronização da mesa.
- Integração de placares e serviços externos.
- Diagnóstico de duplicidade e desempenho.

## Minha contribuição
Levantamento de regras esportivas, requisitos, prototipagem assistida por IA e validação funcional.

## Referências
[Portal](https://github.com/oliveiragabrielhenriquesilva-dot/l3c-portal/blob/docs/portfolio-profissional/README.md) · [Stats](https://github.com/oliveiragabrielhenriquesilva-dot/l3c-stats/blob/docs/portfolio-profissional/README.md) · [API](https://github.com/oliveiragabrielhenriquesilva-dot/l3c-api/blob/docs/portfolio-profissional/README.md).

Os repositórios Stats e API não contêm a implementação completa de produção.
