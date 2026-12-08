# Streaming e concorrência em IA

No terminal, o streaming permite começar a ler enquanto o modelo ainda escreve. Em um lote de perguntas ou em um chat com várias pessoas, a concorrência permite que uma chamada avance enquanto outra aguarda a API. Os seis exemplos usam Python e Groq para mostrar essas escolhas, com e sem LangChain.

<p align="center">
  <img src="assets/streaming-concorrencia-ia.gif" width="640" alt="Animação de três cenários. O terminal exibe trechos de uma resposta. No lote e no chat, duas chamadas ocupam as vagas e a terceira aguarda.">
</p>

## Rode o primeiro exemplo

Use Python 3.11 ou superior. Os exemplos chamam o modelo `openai/gpt-oss-20b` pela API da Groq.

```sh
git clone https://github.com/jvbraga-exe/streaming-concorrencia-ia.git
cd streaming-concorrencia-ia
```

**Windows · PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (!(Test-Path .env)) { Copy-Item .env.example .env }
```

**macOS ou Linux**

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
cp -n .env.example .env
```

Abra o arquivo `.env` e cole sua chave após `GROQ_API_KEY=`. A chave fica na sua máquina. [Obter uma chave no console da Groq](https://console.groq.com/keys)

```sh
python sem_langchain_nosync.py
```

O script pergunta o que é Kafka e imprime cada trecho na mesma linha assim que ele chega. Para testar os outros cenários, execute `python` seguido do nome do arquivo na tabela.

## Guia dos exemplos

| Cenário | Arquivo | O que observar |
| --- | --- | --- |
| Terminal do GIF · SDK da Groq | [sem_langchain_nosync.py](sem_langchain_nosync.py) | `stream=True` entrega uma resposta em trechos por um laço `for`. |
| Lote do GIF · LangChain | [com_langchain_nosync_semaphore.py](com_langchain_nosync_semaphore.py) | `ainvoke()` retorna respostas completas. Entre três perguntas, até duas ocupam uma vaga ao mesmo tempo. |
| Chat do GIF · LangChain | [com_langchain_async_semaphore.py](com_langchain_async_semaphore.py) | Cada conversa usa `astream()` e imprime seu nome ao lado de cada trecho. A terceira conversa aguarda uma das duas vagas. |
| Terminal · LangChain | [com_langchain_nosync.py](com_langchain_nosync.py) | `stream()` oferece o mesmo padrão de leitura do primeiro exemplo usando `ChatGroq`. |
| Uma conversa assíncrona · LangChain | [com_langchain_async.py](com_langchain_async.py) | `async for` lê uma resposta de `astream()`. Uma pausa de 80 ms por trecho facilita acompanhar a saída. |
| Lote · SDK da Groq | [sem_langchain_async.py](sem_langchain_async.py) | `AsyncGroq` e `asyncio.gather()` disparam três perguntas concorrentes e exibem as respostas completas. |

Nos exemplos com `asyncio.Semaphore(2)`, acompanhe as mensagens `Iniciando` e `Concluído`. Quando uma chamada termina, a terceira pode começar. No lote, `gather()` devolve os resultados na ordem das perguntas. No chat, os trechos de pessoas diferentes podem se intercalar no terminal.

## Publicação no LinkedIn

*Streaming e concorrência em IA: quando usar cada um?* está em preparação. [Perfil de João Victor F. Braga no LinkedIn](https://www.linkedin.com/in/jvf-braga/)
