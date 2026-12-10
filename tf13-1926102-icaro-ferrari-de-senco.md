# TF 13 · Arquitetura de Software

Nome: Icaro Ferrari de Senço
RA: 1926102
GitHub: https://github.com/IcaroSenco

---

## Questão 1

Defina arquitetura de software e explique a diferença entre arquitetura e engenharia de
software. Por que as duas precisam andar juntas em um projeto?

**Resposta:**

Arquitetura de software é o conjunto das decisões estruturais de um sistema: como ele se divide em partes, quem conversa com quem, onde mora a regra de negócio e qual banco usar. O que caracteriza essas decisões é que elas são caras de mudar depois. A engenharia é a base de princípios que permite construir com qualidade no dia a dia, como algoritmos, estruturas de dados, orientação a objetos, testes e versionamento. Eu enxergo a diferença como na engenharia civil, que é a minha formação: decidir o tipo de fundação de um prédio é arquitetura, e dimensionar corretamente cada viga é engenharia. As duas precisam andar juntas porque a estrutura do sistema aparece de qualquer jeito, mesmo que ninguém a decida. Código bem escrito dentro de uma estrutura ruim continua difícil de mudar, e um desenho bonito que o código não segue não serve para nada, porque no fim vale o que o sistema faz.

---

## Questão 2

Existe uma disciplina chamada Engenharia de Software, mas não existe uma chamada
Arquitetura de Software. Explique por que isso acontece e em que momentos do curso a
arquitetura passa a ser estudada.

**Resposta:**

Isso acontece porque a engenharia é uma base única, igual para todas as áreas de ADS: terminal, Linux, Git, algoritmos, estruturas de dados, orientação a objetos e código limpo. Ela precisa vir antes e ser vista uma vez só, e é isso que a disciplina de Engenharia de Software cobre. Já a arquitetura não é uma só: cada assunto tem a sua, com decisões e trade-offs próprios, como modelagem e índices no banco de dados, camadas e API na web, e escala e tolerância a falhas na infraestrutura. Por isso a arquitetura começa dentro de cada matéria que vem depois, como Banco de Dados, Desenvolvimento Web e Infraestrutura. Só depois que cada área tem a sua é que elas se juntam na arquitetura do sistema como um todo, que agrega a arquitetura e a engenharia de cada parte. A Aula 13 funcionou como uma prévia desse conceito geral.

---

## Questão 3

Explique o conceito de custo de reversão e por que as decisões arquiteturais são as mais
difíceis de desfazer. Apresente um exemplo de decisão fácil de reverter e um de decisão
difícil de reverter, justificando a diferença.

**Resposta:**

Custo de reversão é quanto tempo, dinheiro e risco custa voltar atrás numa decisão depois que ela já foi tomada e construída. As decisões arquiteturais são as mais difíceis de desfazer porque todo o resto do sistema é construído em cima delas: quanto mais código, dados e pessoas dependem da escolha, mais caro fica trocar. Um exemplo fácil de reverter é renomear uma variável ou uma função: o editor troca em segundos e nada fora daquele trecho é afetado. Um exemplo difícil é trocar o banco de dados de um sistema que já está há um ano em produção, porque é preciso migrar dados reais, reescrever consultas, testar tudo de novo e parar o sistema com cuidado. É como na obra: trocar a cor da tinta é barato, mas trocar a fundação depois do prédio pronto exige escorar a estrutura inteira. Por isso um bom arquiteto tenta adiar as decisões irreversíveis até ter mais informação, ou tornar barato o que seria caro de mudar.

---

## Questão 4

Com o uso de IA, o profissional passa a escrever menos código. Quais competências ganham
importância nesse cenário e por quê? Avalie criticamente a afirmação "a IA vai nivelar o
conhecimento entre os profissionais".

**Resposta:**

Ganham importância entender o problema do cliente, decidir a estrutura do sistema, escrever uma boa especificação e ler e revisar código com critério, porque escrever código ficou barato e julgar o que foi gerado continua escasso. Também pesa saber o que pedir à IA, já que ela devolve uma resposta proporcional à qualidade do pedido, e um pedido bom exige vocabulário técnico e repertório. Eu não concordo que a IA vá nivelar o conhecimento. A mesma promessa foi feita com o buscador e com a internet, e o acesso à informação não virou conhecimento para todo mundo. A IA funciona como um multiplicador: quem tem base consegue direcionar, corrigir e aproveitar, e quem não tem vira só um intermediário entre a pergunta e a resposta, sem acumular nada. Na minha experiência usando IA no trabalho, ela me ajuda muito mais nos assuntos em que eu já sei identificar quando a resposta está errada. A ressalva é que, usada como professor e não como atalho, ela reduz barreiras de aprendizado, então a diferença está na forma de usar.

---

## Questão 5

Descreva as responsabilidades do Tech Lead e do PO e explique onde elas podem entrar em
conflito. Em seguida, explique por que o conhecimento do domínio do cliente (DDD) e a
escrita de uma especificação (spec) são tão importantes para quem trabalha com IA.

**Resposta:**

O PO responde o quê e por quê: ouve o cliente, define a prioridade, decide o que entra no MVP e o critério de aceite. O Tech Lead responde o como: cuida da arquitetura, da qualidade do código, revisa o trabalho do time e protege o que é difícil de mudar. O conflito aparece quando o PO quer entregar mais funcionalidades num prazo curto e o Tech Lead precisa de tempo para fazer uma estrutura que aguente o crescimento, ou seja, valor imediato contra qualidade de longo prazo. Conhecer o domínio do cliente é importante porque a regra de negócio não está em nenhum lugar além da cabeça de quem trabalha no negócio, e nenhuma IA consegue gerá-la sozinha. O DDD ajuda a usar as mesmas palavras do cliente no código e a manter a regra num lugar só. A spec é importante porque a IA executa o que está escrito e não o que você pensou: se a especificação é vaga, o resultado é um código plausível e errado. Com regras, exemplos e critério de aceite escritos, dá para conferir o que a IA entregou em vez de só achar que está certo.

---

## Questão 6

Defina MVP, estimativa de prazo e escalabilidade e explique como cada um influencia as
decisões de arquitetura. Escolha uma abordagem do repertório de arquitetura vista em aula
(EDA, DDD ou SDD) e diga em que tipo de problema você a aplicaria.

**Resposta:**

MVP é a menor versão do produto que já entrega valor real e permite aprender com o uso. Ele influencia a arquitetura porque obriga a escolher o mais simples que funcione agora, sem fechar portas para depois. Estimativa de prazo é a previsão, sempre em faixa e não num ponto exato, de quanto tempo o trabalho vai levar, incluindo o que não é código, como conversa, testes e implantação. Um prazo apertado puxa para soluções conhecidas e reduz o escopo, e não deve reduzir a qualidade escondida. Escalabilidade é a capacidade de continuar funcionando bem quando a carga cresce. Ela pede fronteiras claras e regra de negócio isolada, mas sem otimizar cedo demais para um volume que talvez nunca chegue. Eu aplicaria o DDD em sistemas com regra de negócio complexa, como um sistema de laudos e manutenção predial para condomínios, que é a minha área. Ali termos como vistoria, anomalia, grau de risco e prazo de intervenção têm significados técnicos precisos, e o código precisa usar exatamente essa linguagem para que engenheiros e desenvolvedores se entendam.
