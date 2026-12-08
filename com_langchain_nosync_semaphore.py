"""Lote assíncrono com respostas completas e até duas chamadas simultâneas."""

import asyncio

from langchain_groq import ChatGroq

from configuracao import MODELO, carregar_ambiente


async def main() -> None:
    carregar_ambiente()
    modelo = ChatGroq(model=MODELO, temperature=0.3)
    semaforo = asyncio.Semaphore(2)

    async def gerar_resposta(tema: str) -> str:
        async with semaforo:
            print(f"[{tema}] Iniciando", flush=True)
            resposta = await modelo.ainvoke(f"Explique {tema} em tecnologia em uma frase.")
            print(f"[{tema}] Concluído", flush=True)
            return f"[{tema}] {resposta.text}"

    resultados = await asyncio.gather(
        gerar_resposta("Kafka"),
        gerar_resposta("Redis"),
        gerar_resposta("Golang"),
    )
    for resposta in resultados:
        print(resposta)


if __name__ == "__main__":
    asyncio.run(main())
