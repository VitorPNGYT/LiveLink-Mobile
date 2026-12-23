# LiveLink Mobile

Ferramenta Android para tornar transmissões mobile mais interativas, conectando eventos de lives a overlays e integrações compatíveis com jogos.

> **Estado:** protótipo inicial em desenvolvimento. A versão atual contém apenas o núcleo local de eventos; ainda não se conecta ao TikTok, YouTube nem controla jogos.

## Objetivos

- Interface simples para streamers mobile.
- Receber eventos de plataformas por conectores separados.
- Transformar eventos em ações configuráveis.
- Exibir overlays durante o jogo.
- Oferecer perfis específicos para jogos compatíveis.

## Arquitetura planejada

- `core/`: motor de eventos e configurações.
- `integrations/`: conectores de plataformas e jogos.
- `overlay/`: apresentação de notificações e efeitos.
- `ui/`: interface Android.
- `profiles/`: perfis de interação em JSON.
- `tests/`: testes automatizados.

## Desenvolvimento atual

### 0.1.0-dev: Core System

- Motor local de eventos.
- Regras configuráveis em memória.
- Configurações JSON locais.
- Demonstração executável e testes com unittest.

## Executar a demonstração

Requer Python 3.10 ou superior. Não há dependências externas nesta etapa.

```bash
python main.py
```

## Executar os testes

```bash
python -m unittest discover -s tests -v
```

## Plataformas e compatibilidade

A integração com TikTok e YouTube será implementada em conectores independentes, respeitando as APIs, permissões e limitações de cada plataforma. A integração com jogos dependerá de suporte específico ou de mecanismos de overlay permitidos pelo Android.

## Licença

Distribuído sob a licença MIT. Consulte [LICENSE](LICENSE).
