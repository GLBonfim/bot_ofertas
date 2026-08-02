# Bot de Ofertas com WhatsApp

Um projeto simples e funcional para encontrar ofertas, filtrar produtos com boa margem de desconto e divulgar mensagens automáticas pelo WhatsApp.

## ✨ O que faz

- Busca produtos com base em palavras-chave
- Filtra ofertas com melhor desconto e maior procura
- Gera mensagens prontas para envio
- Pode publicar via WhatsApp Web ou usar um canal de backup
- Mantém controle de ofertas já enviadas para evitar repetição

## 🛠️ Tecnologias

- Python
- python-dotenv
- requests
- pywhatkit

## 📁 Estrutura do projeto

- app.py: ponto principal da execução
- config.py: configuração do comportamento do bot
- providers/: provedores de busca de produtos
- services/: filtro, formatação, histórico e palavras-chave
- publishers/: integração com WhatsApp
- data/: armazenamento local
- tests/: testes simples de validação

## ▶️ Como usar

1. Crie um ambiente virtual
2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Configure o arquivo .env com suas preferências
4. Execute o projeto:

```bash
python app.py
```

## ⚙️ Configurações principais

- POST_ENABLED: ativa ou desativa a publicação
- RUN_ONCE: executa uma única vez ou em loop
- DAILY_OFFERS_MIN e DAILY_OFFERS_MAX: limite diário de envios
- PUBLISH_COOLDOWN_SECONDS: intervalo entre publicações
- WHATSAPP_CHANNEL: canal de envio preferido

## 🔒 Segurança

O arquivo .env contém dados sensíveis e deve ser mantido privado.

## 📌 Observação

Este projeto é uma solução prática para automação de ofertas e pode ser adaptado para diferentes fontes de produtos e canais de comunicação.
