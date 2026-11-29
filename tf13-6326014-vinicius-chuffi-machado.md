# TF 13 · Arquitetura de Software

Nome: Vinicius Chuffi Machado
RA: 6326014
GitHub: https://github.com/ViniCMachado00

> Responda cada questão em texto corrido, de 5 a 10 linhas, com as suas palavras e
> fundamentando o que afirmar. Não copie o slide nem o briefing. Apague as linhas entre
> parênteses ao responder.

---

## Questão 1

Defina arquitetura de software e explique a diferença entre arquitetura e engenharia de
software. Por que as duas precisam andar juntas em um projeto?

**Resposta:**

Arquitetura de software é a forma como um sistema é planejado e organizado, definindo como suas partes vão funcionar e se comunicar. Já a engenharia de software está mais relacionada ao desenvolvimento do sistema, envolvendo a programação, os testes e a manutenção. Podemos dizer que a arquitetura define como o sistema será estruturado, enquanto a engenharia trabalha para tirar esse planejamento do papel. As duas precisam andar juntas porque não adianta ter um bom planejamento se ele não for bem desenvolvido. Da mesma forma, programar sem pensar na estrutura pode gerar problemas no futuro, principalmente na hora de fazer alterações.

---

## Questão 2

Existe uma disciplina chamada Engenharia de Software, mas não existe uma chamada
Arquitetura de Software. Explique por que isso acontece e em que momentos do curso a
arquitetura passa a ser estudada.

**Resposta:**

Acredito que isso acontece porque a arquitetura de software está diretamente ligada à engenharia de software, não sendo necessariamente uma área que precisa de uma disciplina própria. Seus conceitos são aprendidos junto com outros assuntos durante o curso. No começo, estudamos programação e banco de dados, por exemplo, e com o tempo aprendemos a juntar esses conhecimentos para criar sistemas completos. A arquitetura começa a ficar mais presente quando precisamos pensar não apenas em fazer um programa funcionar, mas também em como organizar suas partes, facilitar sua manutenção e permitir que ele cresça.

---

## Questão 3

Explique o conceito de custo de reversão e por que as decisões arquiteturais são as mais
difíceis de desfazer. Apresente um exemplo de decisão fácil de reverter e um de decisão
difícil de reverter, justificando a diferença.

**Resposta:**

Custo de reversão é o trabalho e o gasto necessários para mudar uma decisão que já foi tomada durante o desenvolvimento de um sistema. As decisões de arquitetura costumam ser mais difíceis de mudar porque podem afetar várias partes do projeto. Um exemplo simples de reverter seria mudar a cor ou o texto de um botão em uma aplicação, pois isso exige poucas alterações. Já trocar o banco de dados principal pode ser muito mais complicado, pois exige adaptar o sistema, transferir informações e realizar vários testes. Por isso, decisões que afetam toda a estrutura do software precisam ser pensadas com mais cuidado desde o início.

---

## Questão 4

Com o uso de IA, o profissional passa a escrever menos código. Quais competências ganham
importância nesse cenário e por quê? Avalie criticamente a afirmação "a IA vai nivelar o
conhecimento entre os profissionais".

**Resposta:**

Com a inteligência artificial ajudando a escrever código, acredito que o profissional precisa desenvolver outras habilidades além de programar. Saber analisar problemas, pensar de forma crítica, entender o funcionamento do sistema e identificar erros se torna ainda mais importante. Também é necessário saber explicar para a IA o que realmente precisa ser feito. Sobre a afirmação de que a IA vai nivelar o conhecimento entre os profissionais, não concordo totalmente. Ela pode ajudar bastante quem está começando, mas quem possui uma boa base de conhecimento consegue aproveitar melhor a ferramenta e perceber quando uma resposta está errada ou poderia ser melhorada.

---

## Questão 5

Descreva as responsabilidades do Tech Lead e do PO e explique onde elas podem entrar em
conflito. Em seguida, explique por que o conhecimento do domínio do cliente (DDD) e a
escrita de uma especificação (spec) são tão importantes para quem trabalha com IA.

**Resposta:**

O Tech Lead cuida mais da parte técnica do projeto, orientando os desenvolvedores e ajudando a tomar decisões sobre como o sistema será construído. Já o PO é responsável por entender o que o cliente precisa e definir quais funcionalidades são mais importantes. Os dois podem entrar em conflito quando existe a necessidade de entregar algo rapidamente, mas a equipe técnica percebe que isso pode causar problemas no sistema. O DDD ajuda o profissional a entender melhor as regras e necessidades do negócio do cliente. Já a spec serve para deixar bem explicado o que precisa ser desenvolvido, o que é ainda mais importante quando utilizamos IA, pois quanto mais claras forem as instruções, melhores tendem a ser os resultados.

---

## Questão 6

Defina MVP, estimativa de prazo e escalabilidade e explique como cada um influencia
decisões de arquitetura. Escolha uma abordagem do repertório de arquitetura vista em aula
(EDA, DDD ou SDD) e diga em que tipo de problema você a aplicaria.

**Resposta:**

MVP é uma primeira versão de um produto, contendo apenas as funcionalidades principais para testar se a ideia realmente funciona. A estimativa de prazo é uma previsão de quanto tempo será necessário para desenvolver o projeto. Já a escalabilidade é a capacidade de um sistema crescer e atender mais usuários sem apresentar grandes problemas. Esses três pontos influenciam a arquitetura porque precisamos pensar em como desenvolver algo que funcione, respeitando o tempo disponível e sem dificultar futuras melhorias. Eu utilizaria DDD em um sistema que possui muitas regras de negócio, como um sistema financeiro, pois ele ajuda a organizar o desenvolvimento de acordo com as necessidades e os processos da empresa.