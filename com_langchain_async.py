"""Com LangChain e streaming assíncrono"""

import asyncio

from langchain_groq import ChatGroq

from configuracao import MODELO, carregar_ambiente


async def main() -> None:
    carregar_ambiente()
    modelo = ChatGroq(model=MODELO, temperature=0.3)

    # Exibe a resposta conforme os trechos chegam
    async for chunk in modelo.astream("Explique o que é Kafka"):
        if chunk.text:
            await asyncio.sleep(0.08)
            print(chunk.text, end="", flush=True)
    print()


if __name__ == "__main__":
    asyncio.run(main())
