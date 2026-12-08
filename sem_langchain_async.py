"""Sem streaming, assíncrono, sem LangChain"""

import asyncio

from groq import AsyncGroq

from configuracao import MODELO, carregar_ambiente


async def gerar_resposta(client: AsyncGroq, tema: str) -> str:
    resposta = await client.chat.completions.create(
        model=MODELO,
        messages=[{"role": "user", "content": f"Explique {tema} em tecnologia em uma frase."}],
    )
    return resposta.choices[0].message.content or ""


async def main() -> None:
    carregar_ambiente()
    async with AsyncGroq() as client:
        resultados = await asyncio.gather(
            gerar_resposta(client, "Kafka"),
            gerar_resposta(client, "Redis"),
            gerar_resposta(client, "PostgreSQL"),
        )

    for resultado in resultados:
        print(resultado)


if __name__ == "__main__":
    asyncio.run(main())
