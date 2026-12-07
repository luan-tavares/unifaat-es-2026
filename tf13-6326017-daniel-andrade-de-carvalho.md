# TF 13 · Arquitetura de Software

Nome: Daniel Andrade de Carvalho
RA: 6326017
GitHub: https://github.com/MachineXPC

> Responda cada questão em texto corrido, de 5 a 10 linhas, com as suas palavras e
> fundamentando o que afirmar. Não copie o slide nem o briefing. Apague as linhas entre
> parênteses ao responder.

---

## Questão 1

Defina arquitetura de software e explique a diferença entre arquitetura e engenharia de
software. Por que as duas precisam andar juntas em um projeto?

**Resposta:**

Arquitetura de software é o conjunto de decisões sobre a estrutura do sistema que são difíceis de mudar depois: como ele se
divide em partes, onde ficam as fronteiras, quem fala com quem, qual banco usar, se será um monólito ou vários serviços. A
engenharia de software é o corpo de princípios que permite construir com qualidade, como algoritmos, estruturas de dados,
orientação a objetos, acoplamento e coesão, controle de versão e boas práticas. Eu vejo as duas como pontos de um mesmo
espectro: a engenharia cuida das decisões locais do dia a dia ("como implemento isso bem?") e a arquitetura aplica esses
princípios nas decisões globais ("como organizo isso para poder mudar depois?"). Elas precisam andar juntas porque a
arquitetura emerge das pequenas decisões de engenharia acumuladas, querendo ou não: quem não decide a estrutura acaba tendo
uma por acidente. Engenharia sem visão de arquitetura entrega código bom dentro de uma estrutura ruim, e arquitetura sem
engenharia entrega um diagrama bonito que o código não respeita, e quando o diagrama diz uma coisa e o sistema faz outra, o
que vale é o sistema.

---

## Questão 2

Existe uma disciplina chamada Engenharia de Software, mas não existe uma chamada
Arquitetura de Software. Explique por que isso acontece e em que momentos do curso a
arquitetura passa a ser estudada.

**Resposta:**

Isso acontece porque a base é uma só, mas a arquitetura não. Todo caminho de ADS, seja web, banco de dados, infraestrutura ou
dados, passa pelos mesmos fundamentos: terminal e Linux, Git, algoritmos, estruturas de dados, orientação a objetos e código
limpo. Como essa base é comum e precisa vir antes, ela cabe em uma disciplina só, a Engenharia de Software. Já a arquitetura
começa dentro de cada assunto e tem perguntas e trade-offs próprios: em banco é modelagem, índices e consistência; em web é a
divisão entre front e back e as camadas; em infraestrutura é onde o sistema roda e o que acontece se um servidor cair. Por
isso ela é estudada mais à frente, dentro das disciplinas de Banco de Dados, Desenvolvimento Web e Infraestrutura, cada uma
ensinando a arquitetura do seu tema. Só depois que cada área tem a sua é que elas se juntam na arquitetura do sistema como um
todo, que agrega a arquitetura e também a engenharia de cada parte. A aula de hoje é uma prévia para eu já saber o que
procurar quando isso chegar.

---

## Questão 3

Explique o conceito de custo de reversão e por que as decisões arquiteturais são as mais
difíceis de desfazer. Apresente um exemplo de decisão fácil de reverter e um de decisão
difícil de reverter, justificando a diferença.

**Resposta:**

Custo de reversão é a pergunta "quanto custa voltar atrás depois que decidi isso?". Quanto maior esse custo, mais
arquitetural é a decisão. As decisões de arquitetura são as mais difíceis de desfazer porque todo o resto do sistema é
construído em cima delas: com o tempo o código, os dados, a equipe e até outros sistemas passam a depender da escolha, e
mudar significa mexer em tudo o que se apoia nela. Um exemplo fácil de reverter é o nome de uma variável ou de uma função: um
renomear no editor resolve em segundos e o risco é mínimo. Um exemplo difícil é a escolha do banco de dados: depois de um ano
em produção, trocá-lo exige migrar os dados, reescrever consultas, refazer partes do código que dependiam dele e ainda manter
o sistema no ar durante a troca, o que pode levar meses. A diferença está na quantidade de coisas que dependem da decisão e
no quanto ela fica espalhada pelo sistema, e por isso um bom trabalho de arquitetura é tornar decisões caras em baratas ou
adiá-las até saber mais.

---

## Questão 4

Com o uso de IA, o profissional passa a escrever menos código. Quais competências ganham
importância nesse cenário e por quê? Avalie criticamente a afirmação "a IA vai nivelar o
conhecimento entre os profissionais".

**Resposta:**

Com a IA gerando código em segundos, escrever sintaxe e código repetitivo virou quase commodity, e o que continua escasso é a
capacidade de entender o problema real do cliente, decidir a estrutura do sistema e julgar o que foi gerado. Ganham
importância, então, o conhecimento de domínio, a escrita de especificações claras, a leitura e a revisão crítica de código
(acoplamento, nomes, responsabilidades, riscos) e o repertório de arquitetura para saber o que pedir. Sem base, a pessoa só
aceita ou rejeita o que a IA entrega, no escuro. Sobre a afirmação de que a IA vai nivelar o conhecimento, eu discordo.
Promessa parecida já foi feita com o buscador e os fóruns, e não nivelou nada, porque acesso não é conhecimento. A IA devolve
o que se pede, e o que se pede depende do que a pessoa sabe, então ela funciona como um multiplicador: quem tem base ganha
alavanca, e quem não tem ganha só a ilusão de competência e corre o risco de virar um proxy de informação. Ela reduz
barreiras, mas o que separa as pessoas é usá-la como professor ou como atalho para não aprender.

---

## Questão 5

Descreva as responsabilidades do Tech Lead e do PO e explique onde elas podem entrar em
conflito. Em seguida, explique por que o conhecimento do domínio do cliente (DDD) e a
escrita de uma especificação (spec) são tão importantes para quem trabalha com IA.

**Resposta:**

O PO cuida do que e do porquê: ouve o cliente e o negócio, decide o que entra no MVP e a prioridade, e responde pelo critério
de aceite e pelo valor entregue. O Tech Lead cuida do como: ouve o time e o código, decide a arquitetura e a engenharia,
garante a qualidade e protege o que é difícil de mudar, revisando e destravando o time. O conflito aparece quando o PO quer
entregar mais e mais rápido e o Tech Lead enxerga que aquilo compromete a estrutura, por exemplo cortar testes ou aceitar uma
solução frágil para cumprir o prazo; o equilíbrio está em ceder o escopo, e não a qualidade. Para quem trabalha com IA, o
domínio do cliente é fundamental porque a regra de negócio não está em lugar nenhum além da cabeça das pessoas do negócio, e
a IA não consegue gerá-la por conta própria. Com o DDD, o código usa a linguagem do cliente e a regra mora num lugar só. A
spec é importante porque a IA executa o que está escrito, e não o que estava na cabeça de quem pediu: uma spec vaga vira
código plausível e errado, enquanto uma spec com regra, exemplos e critério de aceite dá o que seguir e permite conferir com
testes.

---

## Questão 6

Defina MVP, estimativa de prazo e escalabilidade e explique como cada um influencia as
decisões de arquitetura. Escolha uma abordagem do repertório de arquitetura vista em aula
(EDA, DDD ou SDD) e diga em que tipo de problema você a aplicaria.

**Resposta:**

MVP é a menor versão do produto que já entrega valor real e permite aprender com o uso. Não é uma versão quebrada, e sim um
recorte combinado com o cliente do que entra e do que fica de fora; na arquitetura, ele obriga a decidir só o necessário
agora, adiando as decisões caras sem fechar portas. Estimativa de prazo é a previsão, em faixa e não em ponto, do tempo para
entregar algo que ainda não se conhece por inteiro; como a incerteza é grande no começo, ela favorece soluções simples, em
pedaços pequenos, e mostra que, entre prazo, escopo e qualidade, o escopo cede primeiro. Escalabilidade é a capacidade de o
sistema continuar funcionando bem quando a carga cresce, com um servidor maior (vertical) ou mais servidores (horizontal);
ela pede fronteiras claras e nada preso a uma máquina só, sem otimizar cedo demais. Das abordagens da aula, eu aplicaria o
DDD em um sistema com muitas regras e vários setores, como pedidos, financeiro e entrega de uma empresa, em que a mesma
palavra ("cliente") muda de sentido em cada área, e vale separar contextos e usar a linguagem do negócio no código.
