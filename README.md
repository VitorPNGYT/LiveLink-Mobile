# LiveLink Mobile

Ferramenta Android em desenvolvimento para tornar transmissões mobile mais interativas, conectando eventos de lives a overlays e integrações compatíveis com jogos.

> **Estado:** protótipo 0.1.0-dev. O dashboard Kivy, o motor local de eventos, configurações JSON, perfis demonstrativos, formatador de overlay e contrato de conectores estão implementados. Não há conexão real com TikTok/YouTube, overlay flutuante de sistema ou controle de jogos nesta versão.

## O que já funciona

- Dashboard mobile-friendly feito com Kivy.
- Simulação local de curtidas, comentários e presentes.
- Registro de eventos na interface.
- Seleção e carregamento de perfis JSON para Sonic, Pokémon e Minecraft.
- Motor de eventos independente da interface.
- Salvamento e carregamento de configurações locais.
- Formatador de mensagens de overlay, ainda sem janela flutuante Android.
- Interface-base para futuros conectores de eventos.
- Testes automatizados com unittest e workflow de CI no GitHub Actions.

## Instalação e execução

Requer Python 3.10 ou superior e Kivy 2.3.1 ou superior.

```bash
python -m pip install -r requirements.txt
python main.py
```

No Android, use um ambiente Python compatível com Kivy. A disponibilidade e o processo de instalação de Kivy variam conforme o ambiente.

## Testes

```bash
python -m unittest discover -s tests -v
```

O GitHub Actions executa os testes automaticamente em pushes e pull requests.

## Estrutura

- `core/`: motor de eventos, configurações e carregamento de perfis.
- `ui/`: dashboard Kivy.
- `profiles/`: perfis demonstrativos em JSON.
- `integrations/`: contrato-base para futuros conectores de plataformas e jogos.
- `overlay/`: preparação de mensagens para overlays.
- `tests/`: testes automatizados.
- `docs/`: notas técnicas, inclusive limitações Android.

## Próximas etapas

1. Conectores de plataformas usando métodos e APIs suportados.
2. Sistema de overlay Android com permissões explícitas.
3. Serviço Android em primeiro plano para execução persistente.
4. Integrações específicas com jogos compatíveis.
5. Empacotamento e testes em aparelhos Android reais.

## Limitações importantes

Um app Kivy comum não pode desenhar automaticamente sobre outros aplicativos nem permanecer ativo sem restrições. Overlays de sistema exigem permissão Android; execução persistente exige integração nativa e serviço em primeiro plano. A integração de jogos depende de suporte específico de cada título. Consulte [notas Android](docs/ANDROID_NOTES.md).

## Licença

Distribuído sob a licença MIT. Consulte [LICENSE](LICENSE).
