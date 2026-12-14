# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa código ou cenários de segurança: entende o contexto, avalia o risco e orienta a correção | "Tenho um servidor Ubuntu de laboratório exposto na internet. Quero avaliar a segurança dele." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Análise de vulnerabilidades**

```
Quero avaliar a segurança de [um código, um servidor ou um sistema] de laboratório.
- O que é e o que faz: [ex: login em Python, servidor Ubuntu com Apache]
- Está exposto à internet: [sim, não, não sei]
- Que dados ele trata: [ex: nenhum dado real, usuários de teste]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── app.py                   Login de laboratório (primeiro vulnerável, depois corrigido)
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO e sobre segurança
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
├── prints/                  Evidências do desafio de segurança
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀

---

# 🛡️ Evolução: DIO Agent mentor de cibersegurança

Entrega do Desafio de Projeto da DIO: evolução do DIO Agent para analisar vulnerabilidades como um profissional de segurança faria, usando apenas arquivos Markdown (nenhum modelo foi treinado).

## A especialização

O agente agora conduz análises de segurança: entende o contexto antes de agir, avalia impacto, probabilidade e severidade e orienta a correção sem entregar a resposta pronta.

Escolhi essa melhoria porque um bom analista não responde direto: pergunta primeiro, mede o risco e ensina o porquê. Um chat genérico costuma despejar comandos sem saber o que roda no servidor; o DIO Agent evoluído faz o contrário.

## Arquivos criados ou alterados

- [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md): o roteiro que o agente segue.
- [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md): explicação da skill para pessoas.
- [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md): conceitos de segurança (vulnerabilidade, ameaça, risco, tríade CIA, boas práticas).
- [`agent/persona.md`](agent/persona.md): nova seção "Quando o assunto é segurança".
- [`AGENTS.md`](AGENTS.md): nova linha na tabela de skills e na base de conhecimento.
- `README.md`: nova linha na tabela de skills e esta seção.
- [`app.py`](app.py): login de laboratório, primeiro vulnerável a SQL Injection e depois corrigido com consulta parametrizada.
- [`prints/`](prints/): evidências do processo.

## Como rodar o agente

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs).
2. Clone este repositório e abra um terminal **dentro da pasta do projeto** (aberto em outro lugar, o Hermes não encontra os arquivos).
3. Digite `hermes` e converse com o agente.

Exemplo de pergunta para testar a skill:

> Tenho um servidor Ubuntu de laboratório exposto na internet. Quero avaliar a segurança dele.

O agente pergunta o contexto antes de sugerir qualquer comando.

## Como foi o processo

1. Criei o `app.py` com um login que monta o SQL juntando o que a pessoa digita.
2. Testei o ataque `admin' --` com uma senha inventada: o login passou (SQL Injection).
3. Pedi ao agente uma análise: ele apontou a falha e citou a técnica **T1190** do MITRE ATT&CK.
4. Corrigi com consulta parametrizada e validei: o mesmo ataque passou a dar "Login negado".
5. Pedi uma nova varredura e o agente confirmou a mitigação.
6. Ensinei a habilidade ao agente com skill, conhecimento, persona e registro no `AGENTS.md`.
7. Testei o agente evoluído e comparei com um chat genérico.

## Evidências

1. `prints/01-teste-falha.png`: `admin' --` com senha inventada dá Login OK (SQL Injection).
2. `prints/02-analise-agente.png`: análise do agente (SQL Injection, MITRE T1190).
3. `prints/03-teste-corrigido.png`: após a correção, o mesmo ataque dá Login negado.
4. `prints/04-nova-varredura.png`: o agente confirma a mitigação.
5. `prints/05-conversa-skill.png`: o agente lê a skill e pergunta o contexto antes de sugerir comandos.
6. `prints/06-chat-generico.png`: a mesma pergunta num chat genérico, que já sai com comandos sem perguntar o contexto.

## Observações

Todos os testes foram feitos só em código local, de laboratório. Pontos a melhorar no `app.py`: guardar a senha com hash (por exemplo, bcrypt) e não deixar credencial fixa no código.