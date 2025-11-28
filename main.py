# 1. Importações necessárias
from difflib import SequenceMatcher
from datetime import datetime
import sys

# 2. Criação da classe ChatBot
class ChatBot:

    # 3. Inicialização
    def __init__(self, name: str, responses: dict[str, str]) -> None:
        self.name = name
        self.responses = responses

    # 4. Função para calcular similaridade entre entrada e respostas salvas
    @staticmethod
    def calcular_similaridade(frase_usuario: str, frase_resposta: str) -> float:
        seq = SequenceMatcher(a=frase_usuario.lower(), b=frase_resposta.lower())
        return seq.ratio()

    # 5. Identificar a melhor resposta
    def obter_melhor_resposta(self, entrada: str) -> tuple[str, float]:
        melhor_similaridade = 0.0
        melhor_resposta = "Não consegui entender o que você quis dizer."

        for pergunta in self.responses:
            similaridade = self.calcular_similaridade(entrada, pergunta)

            if similaridade > melhor_similaridade:
                melhor_similaridade = similaridade
                melhor_resposta = self.responses[pergunta]

        # 6. Regra: se similaridade < 50%, usar resposta padrão
        if melhor_similaridade < 0.50:
            return "Poderia reformular? Não entendi muito bem.", melhor_similaridade

        return melhor_resposta, melhor_similaridade

    # 7. Função principal
    def executar(self) -> None:
        print(f"Olá! Eu me chamo {self.name}. Como posso ajudar?")
        while True:
            entrada = input("Você: ")

            # 8. Sistema de saída pelo chat
            if entrada.lower() in ["sair", "exit", "quit", "tchau", "fechar"]:
                print(f"{self.name}: Até logo!")
                sys.exit()

            resposta, sim = self.obter_melhor_resposta(entrada)

            # 9. Caso a resposta seja especial
            if resposta == "GET_TIME":
                resposta = f"A hora atual é: {datetime.now():%H:%M}"

            print(f"{self.name}: {resposta} (Similaridade: {sim:.2%})")


# 10. Ponto de entrada
def main() -> None:

    # 11. Banco de respostas — mais de 50, criadas como se você fosse perguntar a um chatbot
    respostas = {

        # Perguntas comuns
        "olá": "Oi! Como posso te ajudar hoje?",
        "oi": "Olá! Tudo certo por aí?",
        "quem é você": "Sou um assistente criado para conversar e ajudar no que precisar.",
        "qual seu nome": "Meu nome é Bob. Prazer!",
        "me diga a hora": "GET_TIME",
        "que horas são": "GET_TIME",
        "tchau": "Até mais! Foi bom conversar com você.",

        # Perguntas úteis do dia a dia
        "me explique algo difícil de forma simples": "Claro! Diga o que você quer entender e eu te explico como se fosse para uma criança.",
        "me dê um conselho rápido": "Organize primeiro o que você controla. O resto não merece seu estresse.",
        "como parar a procrastinação": "Defina tarefas pequenas. Começar é o que destrava o resto.",
        "como manter foco": "Remova distrações e trabalhe por blocos de 25 minutos.",
        "como melhorar minha comunicação": "Fale devagar, pense antes e mantenha frases simples.",
        "como estudar melhor": "Use revisão espaçada e pratique com exercícios reais.",
 # Perguntas de curiosidades
        "me conte algo interessante": "Abelhas podem reconhecer rostos humanos — e não esquecem.",
        "uma curiosidade sobre o espaço": "Há mais estrelas no universo observável do que grãos de areia na Terra.",
        "curiosidade sobre tecnologia": "O primeiro domínio da história foi symbolics.com, registrado em 1985.",
        "curiosidade sobre biologia": "Seu estômago troca de revestimento a cada 3 dias para não se digerir.",
        "me diga algo que pouca gente sabe": "Polvos têm três corações e sangue azul.",
        "curiosidade sobre matemática": "O número π nunca repete um padrão — é infinito e irracional.",
        "curiosidade sobre história": "Cleópatra viveu mais próxima do iPhone do que das pirâmides.",
        "curiosidade sobre cérebro humano": "Seu cérebro consome energia equivalente a uma lâmpada de 20W.",

        # Perguntas "inteligentes" para impressionar
        "explique entropia": "É uma medida da desordem ou imprevisibilidade de um sistema.",
        "explique computação quântica": "Usa qubits, que conseguem representar 0 e 1 ao mesmo tempo.",
        "o que é machine learning": "É a capacidade de algoritmos aprenderem padrões a partir de dados.",
        "diferença entre ia e ml": "IA é o campo geral; machine learning é a técnica mais usada dentro dele.",
        "explique concurrency vs parallelism": "Concorrência lida com múltiplas tarefas; paralelismo executa tarefas ao mesmo tempo.",
        "o que é big o notation": "É uma forma de medir o desempenho de um algoritmo.",
        "me explique criptografia": "É o processo de transformar informação em algo ilegível sem uma chave.",
        "o que é um hash": "É uma impressão digital de dados, usada para integridade e segurança.",

        # Perguntas típicas de quem conversa com um chatbot
        "me diga uma piada inteligente": "Por que programadores preferem escuro? Porque luz atrai bugs.",
        "me recomende um hábito diário": "Leia 10 minutos por dia. Parece pouco, mas transforma.",
        "escreva uma frase motivacional": "Faça hoje o que o seu futuro agradeceria.",
        "me dê uma ideia criativa": "Crie listas temáticas semanais de coisas novas para testar.",
        "me explique como organizar minha rotina": "Use três categorias: obrigatório, importante e opcional.",
        "como melhorar meu portfólio": "Mostre projetos reais, código limpo e explicações claras.",
        "como lidar com ansiedade": "Respiração lenta pelo nariz por 4 segundos ajuda muito.",
        "como ter disciplina": "Rotina consistente > motivação momentânea.",

        
    }

    bot = ChatBot(name="Bob", responses=respostas)
    bot.executar()


# 12. Execução
if __name__ == "__main__":
    main()
