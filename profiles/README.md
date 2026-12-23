# Game Profiles

Os arquivos JSON desta pasta são perfis demonstrativos de regras de eventos.

Eles **não** integram, modificam nem controlam Sonic, Pokémon ou Minecraft. Os comandos de jogo são apenas identificadores para futuras integrações específicas, que precisarão de suporte técnico compatível com cada jogo.

Cada perfil contém:
- `id`: identificador único.
- `name`: nome mostrado ao usuário.
- `description`: resumo do perfil.
- `rules`: mapa de tipos de evento para ações do Event Engine.

A interface 0.1.0-dev ainda usa regras locais genéricas para simulação. A leitura e aplicação dinâmica desses perfis será conectada em uma etapa posterior.
