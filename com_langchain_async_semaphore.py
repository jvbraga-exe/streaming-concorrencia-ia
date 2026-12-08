"""Três conversas em streaming, com até duas chamadas simultâneas."""

import asyncio

from langchain_groq import ChatGroq

from configuracao import MODELO, carregar_ambiente


async def main() -> None:
    carregar_ambiente()
    modelo = ChatGroq(model=MODELO, temperature=0.3)
    semaforo = asyncio.Semaphore(2)
    pergunta = "O que é um buraco negro? Responda em uma linha."

    async def gerar_resposta(nome: str) -> None:
        # A conversa ocupa a vaga até o último trecho da resposta.
        async with semaforo:
            print(f"[{nome}] Iniciando", flush=True)
            async for chunk in modelo.astream(pergunta):
                if chunk.text:
                    print(f"[{nome}] {chunk.text}", flush=True)
            print(f"[{nome}] Concluído", flush=True)

    await asyncio.gather(
        gerar_resposta("Pedro"),
        gerar_resposta("Paula"),
        gerar_resposta("Ana"),
    )


if __name__ == "__main__":
    asyncio.run(main())
