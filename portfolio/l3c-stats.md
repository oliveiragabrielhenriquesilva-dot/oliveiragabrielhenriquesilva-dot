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


## Galeria de capturas

Capturas reais da interface, preparadas para apresentação de portfólio com ocultação de informações sensíveis.

### Portal público — abertura da temporada

![Portal público — abertura da temporada](../portal-home.png)

### Calendário de partidas

![Calendário de partidas](../portal-jogos.png)

### Visão da franquia

![Visão da franquia](../portal-franquia.png)

### Perfil de atleta (dados ocultados)

![Perfil de atleta (dados ocultados)](../portal-atleta.png)

### Histórico e rankings

![Histórico e rankings](../portal-historico.png)

### Melhores marcas

![Melhores marcas](../portal-melhores-marcas.png)

### Página institucional L3C Stats

![Página institucional L3C Stats](../stats-home.png)

### Autenticação por perfis

![Autenticação por perfis](../stats-login.png)

### Administração global

![Administração global](../stats-master.png)

### Mesa operacional

![Mesa operacional](../stats-mesa.png)
