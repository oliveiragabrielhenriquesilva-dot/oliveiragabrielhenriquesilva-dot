# FE Broadcast — projeto em desenvolvimento

## Objetivo
Centralizar transmissões esportivas, permitindo alternar câmera IP e produção narrada, com placar integrado ao sistema esportivo.

## Arquitetura conceitual
```mermaid
flowchart LR
 A[Câmera IP] --> R[Recepção de vídeo]
 B[OBS] --> R
 S[L3C Stats] --> O[Overlay de placar]
 R --> P[Composição]
 O --> P
 P --> Y[Plataforma de transmissão]
```

## Questões técnicas
RTMP, compatibilidade de codecs, estabilidade de rede, sincronização de placar e recuperação de transmissão.

## Estado
Projeto em desenvolvimento. O diagrama representa a proposta, não uma infraestrutura validada de ponta a ponta. Ainda não existe repositório dedicado público.
