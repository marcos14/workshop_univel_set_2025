# Workshop: Transforme Programas em Agentes de Decisão Inteligentes com LLMs

## 📋 Sobre o Evento

**Título:** Transforme Programas em Agentes de Decisão Inteligentes com LLMs  
**Subtítulo:** Uma introdução prática ao futuro da automação com LangChain e N8N

Este workshop foi desenvolvido para ensinar como transformar programas tradicionais em agentes inteligentes capazes de interpretar, decidir e agir utilizando Large Language Models (LLMs).

### 🎯 Objetivos do Workshop

- Compreender a união poderosa entre IA (LLMs) e automação
- Aprender sobre agentes inteligentes: softwares que interpretam, decidem e agem
- Responder à pergunta: "E se seus programas pudessem 'pensar' e tomar decisões por você?"

### 📚 Conteúdo Programático

#### **Módulo 1: Boas-vindas e Introdução**
- Conceitos fundamentais sobre agentes inteligentes
- Visão geral do potencial dos LLMs na automação

#### **Módulo 2: Desvendando os LLMs**
- **O que são LLMs:** "Super cérebros" treinados para entender e gerar texto
- **Como interagir:** Através de Prompts (instruções/perguntas)
- **Capacidades:** Resumir, classificar, extrair informações
- **Limitações:** Natureza preditiva e potencial para "alucinações"

#### **Módulo 2: A Arte do Prompt**
- Princípio fundamental: "Lixo entra, lixo sai"
- **Técnicas essenciais:**
  - Clareza e especificidade
  - Fornecimento de contexto
  - Definição de personas
  - Especificação de formato de resposta

#### **Módulo 2: Técnicas Avançadas de Prompt**
- **Zero-Shot:** Perguntas diretas sem exemplos
- **Few-Shot:** Aprendizado por exemplos (1-2 casos)
- **Chain-of-Thought:** Raciocínio passo a passo

#### **Módulo 3: Agentes com Código**
- **Definição:** Sistema que usa LLM para raciocinar, planejar e agir
- **Componentes essenciais:**
  - **Cérebro (LLM):** Modelo que processa informações
  - **Personalidade (Prompt):** Regras e papel do agente
  - **Memória (Histórico):** Contexto da conversa
  - **Ferramentas (Tools):** Ações executáveis

#### **Módulo 4: Primeiro Agente Prático**
- Construção de agente conversacional com LangChain
- Implementação de personalidade e memória
- Loop de conversa interativo

#### **Módulo 5: N8N - Automação Low-Code**
- **Conceito:** "Lego digital" para conectar apps
- **Interface visual e intuitiva**
- **Componentes:**
  - Triggers (Gatilhos)
  - Nodes (Nós de ação)
  - Connections (Fluxo de dados)

#### **Módulo 6: A Sinergia Perfeita**
- **N8N como Orquestrador:** Busca e organiza dados
- **LLM como Cérebro:** Analisa e decide
- **N8N como Executor:** Implementa ações
- **Resultado:** Transformação de programas reativos em agentes proativos

#### **Módulo 7: Demonstração Prática**
- **Projeto:** Analisador Inteligente de Comentários de Clientes
- **Fluxo:** Google Sheets ➔ N8N ➔ LLM ➔ N8N ➔ Google Sheets
- Análise automática de sentimento e categorização

### 🔗 Recursos Adicionais

- [Documentação do LangChain](https://python.langchain.com/)
- [Documentação do N8N](https://n8n.io/)

---

## 🤖 ChatAgent - Implementação Prática

O arquivo `dev.py` contém a implementação prática de um agente conversacional desenvolvido durante o workshop, demonstrando os conceitos apresentados.

### 📁 Estrutura do Projeto

```
workshop_univel_set_2025/
├── dev.py              # Implementação do agente conversacional
├── apresentacao.html   # Slides do workshop
├── requirements.txt    # Dependências do projeto
├── development.ipynb   # Notebook de desenvolvimento
└── README.md          # Este arquivo
```

### 🚀 Funcionalidades

O `ChatAgent` implementa um agente conversacional completo com as seguintes características:

#### **Componentes Principais**

1. **LLM Integration**: Utiliza OpenAI GPT-4o como modelo base
2. **Personality**: Agente amigável com personalidade de torcedor do Grêmio
3. **Memory Management**: Sistema de histórico para conversas contextuais
4. **Interactive Chat**: Interface de chat via terminal

#### **Métodos Disponíveis**

##### `__init__(model="gpt-4o", temperature=0.1)`
- Inicializa o agente com modelo e temperatura configuráveis
- **Parâmetros:**
  - `model`: Modelo OpenAI (padrão: "gpt-4o")
  - `temperature`: Controle de criatividade (0.0-1.0, padrão: 0.1)

##### `add_message(content, message_type="human")`
- Adiciona mensagens ao histórico da conversa
- **Parâmetros:**
  - `content`: Conteúdo da mensagem
  - `message_type`: "human" para usuário, "ai" para IA
- **Retorna:** Lista atualizada da conversa

##### `send_message(message)`
- Envia mensagem para a IA e obtém resposta
- **Parâmetros:**
  - `message`: Mensagem do usuário
- **Retorna:** Resposta da IA (AIMessage)

##### `get_conversation_history()`
- Obtém histórico em formato legível
- **Retorna:** Lista de tuplas (conteúdo, tipo)

##### `clear_conversation()`
- Limpa histórico da conversa atual

##### `chat_loop()`
- Inicia chat interativo no terminal
- **Comandos especiais:**
  - `'quit'`: Encerra o chat
  - `'clear'`: Limpa o histórico

### ⚙️ Configuração

#### **Pré-requisitos**

1. Python 3.8+
2. Chave API da OpenAI
3. Arquivo `.env` com a variável `OPENAI_API_KEY`

#### **Instalação**

```bash
# Clone o repositório (se aplicável)
cd workshop_univel_set_2025

# Crie e ative o ambiente virtual
python3.11 -m venv .venv
source .venv/bin/activate  # No Windows: .venv\Scripts\activate

# Instale as dependências
pip install -r requirements.txt

# Configure a chave da API
echo "OPENAI_API_KEY=sua_chave_aqui" > .env
```

#### **Dependências**

- `langchain`: Framework para desenvolvimento de aplicações com LLMs
- `langchain_openai`: Integração com modelos OpenAI
- `langgraph`: Construção de grafos de agentes
- `python-dotenv`: Carregamento de variáveis de ambiente

### 🎮 Uso

#### **Execução Básica**

```bash
python dev.py
```

#### **Exemplos de Uso**

```python
from dev import ChatAgent

# Criar instância do agente
agent = ChatAgent()

# Enviar mensagem única
response = agent.send_message("E aí, tudo bem?")
print(response.content)

# Chat interativo
agent.chat_loop()

# Visualizar histórico
history = agent.get_conversation_history()
for content, msg_type in history:
    print(f"{msg_type}: {content}")
```

#### **Personalização**

```python
# Agente mais criativo
creative_agent = ChatAgent(temperature=0.8)

# Modelo diferente
alt_agent = ChatAgent(model="gpt-3.5-turbo")
```

### 🔧 Arquitetura Técnica

O agente segue a arquitetura padrão apresentada no workshop:

1. **Prompt Template**: Define personalidade e contexto
2. **LLM Chain**: Pipeline de processamento (Prompt ➔ LLM)
3. **Memory Management**: Sistema de histórico persistente
4. **Message Handling**: Gerenciamento de tipos de mensagem

### 🎯 Casos de Uso

- **Chatbots personalizados**: Base para assistentes virtuais
- **Análise conversacional**: Processamento de diálogos
- **Prototipagem rápida**: Teste de conceitos de IA
- **Educação**: Demonstração de conceitos de LLM

### 🚨 Considerações

- **API Costs**: Monitore uso da API OpenAI
- **Rate Limits**: Respeite limites de requisições
- **Data Privacy**: Não compartilhe informações sensíveis
- **Error Handling**: Implemente tratamento robusto de erros em produção

### 🤝 Contribuição

Este código serve como base educacional e pode ser expandido com:

- Diferentes personalidades/prompts
- Integração com outras APIs
- Sistema de ferramentas (tools)
- Interface gráfica
- Persistência de dados

---

## 📄 Licença

Este projeto foi desenvolvido para fins educacionais como parte do workshop sobre agentes inteligentes com LLMs.

## 📞 Suporte

Para dúvidas sobre a implementação ou conceitos do workshop, consulte:
- Documentação oficial do LangChain
- Comunidade OpenAI
- Recursos do N8N

---

*Desenvolvido durante o Workshop "Transforme Programas em Agentes de Decisão Inteligentes com LLMs"*
