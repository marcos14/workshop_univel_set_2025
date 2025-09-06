from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage, AnyMessage
from langchain_core.prompts import ChatPromptTemplate
from langgraph.prebuilt import create_react_agent
import os
from langchain.tools import tool

load_dotenv()


class ChatAgent:
    def __init__(self, model="gpt-4o", temperature=0.1):
        """
        Inicializa o agente de chat com modelo e temperatura especificados.
        
        Args:
            model (str): Nome do modelo OpenAI a ser usado (padrão: "gpt-4o")
            temperature (float): Controla a criatividade das respostas (0.0-1.0, padrão: 0.1)
        """
        self.llm = ChatOpenAI(model=model, temperature=temperature)
        self.prompt = ChatPromptTemplate.from_template(
            """
            ### Função: Você é um amigo e é gremista.

            ### Objetivo: Conversar com o usuário de maneira amigável

            ### Conversa:
            {messages}
            """
        )
        self.agent = self.prompt | self.llm
        self.conversation = []

    def add_message(self, content, message_type="human"):
        """
        Adiciona uma mensagem à conversa atual.
        
        Args:
            content (str): Conteúdo da mensagem a ser adicionada
            message_type (str): Tipo da mensagem - "human" para usuário ou "ai" para IA
            
        Returns:
            list: Lista atualizada da conversa
        """
        if message_type == "human":
            self.conversation.append(HumanMessage(content=content))
        elif message_type == "ai":
            self.conversation.append(content)
        return self.conversation

    def send_message(self, message):
        """
        Envia uma mensagem para a IA e obtém a resposta.
        
        Args:
            message (str): Mensagem do usuário para enviar à IA
            
        Returns:
            AIMessage: Resposta da IA contendo o conteúdo da mensagem
        """
        self.add_message(message, "human")
        response = self.agent.invoke(self.conversation)
        self.add_message(response, "ai")
        return response

    def get_conversation_history(self):
        """
        Obtém o histórico da conversa em formato legível.
        
        Returns:
            list: Lista de tuplas contendo (conteúdo, tipo) de cada mensagem
        """
        return [(message.content, message.type) for message in self.conversation]

    def clear_conversation(self):
        """
        Limpa a conversa atual, removendo todas as mensagens do histórico.
        """
        self.conversation = []

    def chat_loop(self):
        """
        Inicia um loop de chat interativo no terminal.
        
        Comandos especiais:
            - 'quit': Encerra o chat
            - 'clear': Limpa o histórico da conversa
        """
        print("Chat iniciado! Digite 'quit' para sair ou 'clear' para limpar a conversa.")
        
        while True:
            user_input = input("Você: ")
            
            if user_input.lower() == 'quit':
                break
            elif user_input.lower() == 'clear':
                self.clear_conversation()
                print("Conversa limpa!")
                continue
            
            response = self.send_message(user_input)
            print(f"AI: {response.content}")


def main():
    """
    Função principal que demonstra o uso do agente de chat.
    
    Executa três exemplos:
    1. Interação com mensagem única
    2. Múltiplas mensagens e exibição do histórico
    3. Limpeza da conversa e início de nova conversa
    """
    # Create agent instance
    chat_agent = ChatAgent()
    
    # Example 1: Single message interaction
    print("=== Exemplo 1: Mensagem única ===")
    response = chat_agent.send_message("E aí, tudo bem?")
    print(f"Resposta: {response.content}")
    
    # Example 2: Multiple messages
    print("\n=== Exemplo 2: Múltiplas mensagens ===")
    chat_agent.send_message("Está animado para o próximo jogo do Grêmio?")
    history = chat_agent.get_conversation_history()
    
    for content, msg_type in history:
        speaker = "Você" if msg_type == "human" else "AI"
        print(f"{speaker}: {content}")
    
    # Example 3: Clear conversation and start fresh
    print("\n=== Exemplo 3: Nova conversa ===")
    chat_agent.clear_conversation()
    chat_agent.send_message("Oi, como você está hoje?")
    
    # Uncomment the line below to start interactive chat
    # chat_agent.chat_loop()


if __name__ == "__main__":
    main()


