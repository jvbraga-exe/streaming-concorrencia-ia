"""Com streaming síncrono, sem LangChain"""

from groq import Groq

from configuracao import MODELO, carregar_ambiente


def main() -> None:
    carregar_ambiente()
    pergunta = "Explique o que é Kafka na área de tecnologia, de forma bem curta"
    with Groq() as client:
        stream = client.chat.completions.create(
            model=MODELO,
            messages=[{"role": "user", "content": pergunta}],
            stream=True,
        )

        # Alguns eventos trazem apenas metadados.
        for chunk in stream:
            if chunk.choices:
                conteudo = chunk.choices[0].delta.content
                if conteudo:
                    print(conteudo, end="", flush=True)
    print()


if __name__ == "__main__":
    main()
