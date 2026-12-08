"""Com streaming síncrono, usando LangChain"""

from langchain_groq import ChatGroq

from configuracao import MODELO, carregar_ambiente


def main() -> None:
    carregar_ambiente()
    modelo = ChatGroq(model=MODELO, temperature=0.3)

    for chunk in modelo.stream("Explique o que é Kafka de forma bem curta"):
        if chunk.text:
            print(chunk.text, end="", flush=True)
    print()


if __name__ == "__main__":
    main()
