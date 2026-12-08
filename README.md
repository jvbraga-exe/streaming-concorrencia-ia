# Streaming e concorrência em IA

Desenvolvi este projeto em Python para mostrar quando vale usar streaming, concorrência ou os dois em aplicações de IA. Implementei seis exemplos com a API da Groq, com e sem LangChain, cobrindo três cenários: uma resposta no terminal, um lote de chamadas e um chat com vários usuários.

**Autor:** João Victor F. Braga.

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

## Aplicabilidade em produção

A decisão começa pela experiência de quem usa o sistema: precisa ler a resposta antes de ela terminar? Há outras chamadas independentes que podem avançar enquanto uma delas espera? Streaming resolve a primeira questão; concorrência, a segunda.

| Cenário | Como eu aplicaria |
| --- | --- |
| Uma tarefa em background, como classificar um chamado ou extrair um JSON | Receba a resposta completa, sem streaming. Para um worker isolado, uma chamada síncrona com timeout pode bastar. Valide o resultado antes de gravar no banco ou disparar outra ação. |
| Lote de documentos ou chamados | Use `ainvoke()` ou um SDK assíncrono para obter respostas completas. Nos exemplos, `gather()` coordena poucas tarefas e o semáforo limita quantas chamadas ficam ativas. Para um lote grande, leia de uma fila com um número fixo de workers ou divida em lotes limitados. Salve cada resultado assim que ficar pronto e evite duplicatas se precisar reprocessar um item. |
| Chat ou assistente com vários usuários | Use `astream()` ou o streaming assíncrono do SDK para repassar os fragmentos à interface conforme chegam, por exemplo via SSE. Mantenha cada resposta na conexão certa. Se o cliente desistir e o resultado não for mais necessário, encerre o stream, cancele a chamada quando o SDK permitir e libere a vaga. |

### O que cuidar quando o volume cresce

- **Limite local e limite global:** `Semaphore(2)` limita a duas chamadas ativas no processo. Três processos com o mesmo limite podem ter até seis chamadas no total. Se a restrição for global, coordene as vagas em uma fila ou em um mecanismo compartilhado entre as instâncias.
- **Concorrência e cota são coisas diferentes:** controlar chamadas simultâneas não garante respeito a limites por minuto. Ao receber `429`, respeite `Retry-After` quando informado e limite as novas tentativas. Em um chat, evite repetir silenciosamente uma resposta que já começou a aparecer.
- **Meça antes de trocar de modelo:** acompanhe o tempo na fila, o tempo até o primeiro texto visível e o tempo total. Assim dá pra distinguir um gargalo de capacidade, uma demora do provedor e um servidor ou interface que está segurando os fragmentos.

Os scripts deste repositório demonstram os comportamentos. Fila de produção, coordenação entre instâncias e cancelamento na interface são adaptações propostas, não recursos implementados aqui.

## Publicação no LinkedIn

*Streaming e concorrência em IA: quando usar cada um?* está em preparação. [Perfil de João Victor F. Braga no LinkedIn](https://www.linkedin.com/in/jvf-braga/)
