# Fundamentos de segurança

## Conceitos-chave

- **Vulnerabilidade:** uma fraqueza em um sistema, código ou configuração que pode ser explorada. Exemplo: montar uma consulta SQL juntando o que a pessoa digitou.
- **Ameaça:** quem ou o que pode explorar a fraqueza (uma pessoa mal-intencionada, um programa automatizado).
- **Risco:** a chance de a ameaça explorar a vulnerabilidade, combinada com o dano que isso causaria. Risco = probabilidade x impacto.

## Tríade CIA

- **Confidencialidade:** só quem tem permissão acessa a informação.
- **Integridade:** a informação não é alterada de forma indevida.
- **Disponibilidade:** o sistema e os dados estão acessíveis quando necessários.

Ao analisar uma falha, vale perguntar qual dessas três propriedades ela afeta.

## Severidade

Classifique em baixa, média, alta ou crítica, considerando impacto (o que se perde), probabilidade (quão fácil é explorar) e exposição (está na internet ou só local).

## Boas práticas

- Use **consultas parametrizadas** em vez de montar SQL com texto digitado.
- Valide e trate toda entrada do usuário.
- Aplique o **privilégio mínimo**: cada pessoa e sistema só com o acesso necessário.
- Mantenha sistemas e dependências **atualizados**.
- Guarde senhas com **hash** (por exemplo, bcrypt), nunca em texto puro.
- Não deixe credenciais fixas no código.
- Teste só em ambientes de laboratório seus.

## Referências

- **OWASP Top 10:** lista das falhas mais comuns em aplicações web.
- **MITRE ATT&CK:** catálogo de técnicas usadas por atacantes (por exemplo, T1190, exploração de aplicação exposta).