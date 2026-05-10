# JARVIS - Assistente de Voz Inteligente

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-orange.svg)

Um assistente de voz avançado inspirado no universo do Homem de Ferro, desenvolvido em Python. O JARVIS utiliza reconhecimento de fala, síntese de voz e inteligência artificial para interagir de forma natural e eficiente.

## 🚀 Funcionalidades

- **Reconhecimento de Voz**: Processa comandos de voz em português brasileiro usando Google Speech Recognition.
- **Síntese de Voz**: Respostas audíveis via pyttsx3 para uma experiência imersiva.
- **Inteligência Artificial**: Integração com OpenAI GPT-4o-mini para respostas inteligentes e contextuais.
- **Memória Conversacional**: Mantém histórico de conversas para interações mais naturais.
- **Comandos Integrados**: Suporte a comandos específicos como abrir YouTube, Spotify, VS Code e consultar hora.
- **Interface Rica**: Exibição visual elegante com Rich para melhor experiência no terminal.

## 📋 Pré-requisitos

- Python 3.8 ou superior
- Chave de API do OpenAI (para funcionalidades de IA)
- Microfone para entrada de voz
- Alto-falantes para saída de voz

## 🛠️ Instalação

1. **Clone o repositório**:

   ```bash
   git clone https://github.com/seu-usuario/jarvis.git
   cd jarvis
   ```

2. **Crie um ambiente virtual**:

   ```bash
   python -m venv .venv
   ```

3. **Ative o ambiente virtual**:
   - Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source .venv/bin/activate
     ```

4. **Instale as dependências**:

   ```bash
   pip install -r requirements.txt
   ```

5. **Configure as variáveis de ambiente**:
   - Crie um arquivo `.env` na raiz do projeto
   - Adicione sua chave da OpenAI:
     ```
     OPENAI_API_KEY=sua_chave_aqui
     ```

## 🎯 Uso

1. **Execute o JARVIS**:

   ```bash
   python main.py
   ```

2. **Interaja por voz**:
   - Diga comandos como "Abrir YouTube", "Que horas são?", ou faça perguntas gerais
   - O JARVIS responderá tanto visualmente quanto por voz

3. **Comandos especiais**:
   - "Encerrar", "Desligar" ou "Sair" para finalizar o programa

## 📁 Estrutura do Projeto

```
jarvis/
├── main.py              # Arquivo principal de execução
├── config.py            # Configurações e variáveis de ambiente
├── requirements.txt     # Dependências do projeto
├── .env                 # Arquivo de variáveis de ambiente (não versionado)
├── core/
│   ├── brain.py         # Lógica de IA e integração OpenAI
│   ├── commands.py      # Comandos específicos integrados
│   └── memory.py        # Gerenciamento de memória conversacional
├── voice/
│   ├── stt.py           # Reconhecimento de fala (Speech-to-Text)
│   └── tts.py           # Síntese de voz (Text-to-Speech)
└── data/
    └── memory.json      # Arquivo de armazenamento da memória
```

## 🔧 Configuração

### Personalização

- **Modelo OpenAI**: Altere em `config.py` para outros modelos suportados
- **Nome do Assistente**: Modifique `ASSISTANT_NAME` em `config.py`
- **Nome do Usuário**: Atualize `USER_NAME` em `config.py`

### Voz

- **Velocidade**: Ajuste em `voice/tts.py` (padrão: 180 palavras/minuto)
- **Volume**: Configure em `voice/tts.py` (padrão: 1.0)

## 🤝 Contribuição

Contribuições são bem-vindas! Para contribuir:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## ⚠️ Avisos

- **Chave OpenAI**: Mantenha sua chave de API segura e nunca a commite no repositório
- **Privacidade**: O reconhecimento de voz é processado localmente, mas as interações com IA são enviadas para a OpenAI
- **Compatibilidade**: Testado principalmente no Windows; pode requerer ajustes para outros sistemas

## 🆘 Suporte

Se encontrar problemas:

1. Verifique se todas as dependências estão instaladas
2. Confirme que a chave OpenAI está configurada corretamente
3. Teste o microfone e alto-falantes
4. Abra uma issue no repositório com detalhes do erro

---

