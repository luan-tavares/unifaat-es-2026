# TF 13 · Arquitetura de Software

Nome: Vinícius Gonçalves Amaro
RA: 6326015
GitHub: https://github.com/vinigamaro1-eng

---

## Questão 1

Defina arquitetura de software e explique a diferença entre arquitetura e engenharia de
software. Por que as duas precisam andar juntas em um projeto?

**Resposta:**

Arquitetura de software é o conjunto de decisões de um sistema que ficam caras de mudar
depois, como a divisão em partes, quem conversa com quem, onde fica a regra de negócio e qual
banco de dados usar. A engenharia é a base de princípios que usamos para construir bem cada
parte: algoritmos, estruturas de dados, orientação a objetos, código limpo, Git. A diferença
está no alcance: a engenharia resolve "como faço isso direito aqui", e a arquitetura resolve
"como organizo o todo para conseguir mudar depois". Elas precisam andar juntas porque uma sem
a outra dá errado: com só engenharia, cada arquivo fica bonito mas a estrutura geral acontece
por acidente; com só arquitetura, o desenho fica no papel e o código acaba fazendo outra coisa.

---

## Questão 2

Existe uma disciplina chamada Engenharia de Software, mas não existe uma chamada
Arquitetura de Software. Explique por que isso acontece e em que momentos do curso a
arquitetura passa a ser estudada.

**Resposta:**

Porque existe uma base que serve para todo mundo, não importa a área que a pessoa siga:
terminal, Git, lógica, estruturas de dados, orientação a objetos e código limpo. Essa base
precisa vir antes e é o que a Engenharia de Software ensina. A arquitetura, ao contrário, não é
uma só: cada área tem as suas próprias decisões e trade-offs (como modelar um banco, como
separar front e back na web, como fazer a infraestrutura aguentar carga). Por isso ela é
estudada dentro de cada disciplina mais para frente, como Banco de Dados, Desenvolvimento Web
e Infraestrutura. Depois, essas arquiteturas se juntam na arquitetura do sistema inteiro, que
precisa entender o que cada parte exige.

---

## Questão 3

Explique o conceito de custo de reversão e por que as decisões arquiteturais são as mais
difíceis de desfazer. Apresente um exemplo de decisão fácil de reverter e um de decisão
difícil de reverter, justificando a diferença.

**Resposta:**

Custo de reversão é quanto tempo, dinheiro e esforço custa voltar atrás em uma decisão. As
decisões de arquitetura são as mais difíceis de desfazer porque todo o resto do sistema é
construído em cima delas: quanto mais código depende de uma escolha, mais coisa quebra se ela
mudar. Um exemplo fácil de reverter é renomear uma variável ou uma função: o editor troca em
segundos e nada fora dali é afetado. Um exemplo difícil é trocar o banco de dados de um sistema
que já está em produção há um ano: os dados precisam ser migrados, as consultas reescritas e
tudo precisa ser testado de novo, o que pode levar meses. Por isso, uma parte do trabalho de
arquitetura é tentar deixar as decisões mais baratas de mudar ou adiar as irreversíveis até
ter mais informação.

---

## Questão 4

Com o uso de IA, o profissional passa a escrever menos código. Quais competências ganham
importância nesse cenário e por quê? Avalie criticamente a afirmação "a IA vai nivelar o
conhecimento entre os profissionais".

**Resposta:**

Ganham importância entender o problema do cliente, decidir a estrutura do sistema e saber
revisar o código que a IA gera, verificando se está certo, se é seguro e se a equipe consegue
manter. Isso acontece porque gerar código ficou barato, mas julgar se ele presta continua
dependendo de quem tem base. Eu não concordo que a IA vá nivelar o conhecimento. A IA responde
conforme o que a pessoa pede, e quem tem mais repertório sabe pedir melhor e percebe quando a
resposta está errada. Quem não tem base acaba só repassando a resposta sem aprender nada, e
pode achar que sabe sem saber. Ter acesso à mesma ferramenta não significa saber usar do mesmo
jeito, assim como o Google não deixou todo mundo com o mesmo conhecimento. Para mim, a IA tende
a aumentar a diferença entre quem estuda e quem não estuda.

---

## Questão 5

Descreva as responsabilidades do Tech Lead e do PO e explique onde elas podem entrar em
conflito. Em seguida, explique por que o conhecimento do domínio do cliente (DDD) e a
escrita de uma especificação (spec) são tão importantes para quem trabalha com IA.

**Resposta:**

O PO cuida do "o quê" e do "por quê": ouve o cliente, decide o que entra no MVP, define as
prioridades e os critérios de aceite. O Tech Lead cuida do "como": escolhe a arquitetura,
cuida da qualidade do código e ajuda o time a destravar os problemas. O conflito aparece
principalmente com o prazo: o PO quer entregar mais coisas rápido, e o Tech Lead quer fazer do
jeito certo para não criar um problema caro de mudar depois. Com a IA, conhecer o domínio do
cliente fica ainda mais importante, porque a regra de negócio só existe na cabeça das pessoas
do negócio e a IA não tem como adivinhar. A spec é o que transforma esse conhecimento em algo
escrito, com regras e exemplos. A IA faz exatamente o que está escrito, então uma spec vaga gera
um código que parece certo mas erra justamente na regra que ninguém escreveu.

---

## Questão 6

Defina MVP, estimativa de prazo e escalabilidade e explique como cada um influencia as
decisões de arquitetura. Escolha uma abordagem do repertório de arquitetura vista em aula
(EDA, DDD ou SDD) e diga em que tipo de problema você a aplicaria.

**Resposta:**

MVP é a menor versão do produto que já resolve um problema de verdade e permite aprender com o
uso. Ele influencia a arquitetura porque obriga a escolher só o essencial para a primeira
entrega, sem construir coisa que ninguém pediu ainda. Estimativa de prazo é a previsão de
quanto tempo algo vai levar, e deve ser dada em faixa, porque no começo há muita incerteza; um
prazo apertado faz cortar escopo, e não qualidade. Escalabilidade é o sistema continuar
funcionando bem quando o uso cresce; não vale otimizar para milhões de usuários antes de ter
cem, mas a arquitetura também não pode fechar a porta para crescer. Da lista, eu aplicaria a
EDA (arquitetura orientada a eventos) em uma loja virtual: quando um pedido é criado, o
estoque, o e-mail de confirmação e a cobrança reagem a esse evento separadamente, sem que o
pedido precise conhecer cada um deles.
