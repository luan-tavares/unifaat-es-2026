# TF 13 · Arquitetura de Software

Nome: Matheus Santos Aguero
RA: 6326149
GitHub: https://github.com/imatheusaguero-lab

> Responda cada questão em texto corrido, de 5 a 10 linhas, com as suas palavras e
> fundamentando o que afirmar. Não copie o slide nem o briefing. Apague as linhas entre
> parênteses ao responder.

---

## Questão 1

Defina arquitetura de software e explique a diferença entre arquitetura e engenharia de
software. Por que as duas precisam andar juntas em um projeto?

**Resposta:**

A **arquitetura de software** define:
a estrutura fundamental do sistema e suas principais decisões técnicas; 
como as tecnologias utilizadas no front-end e no back-end;
o tipo de banco de dados;
a infraestrutura (on-premises, cloud ou híbrida);
a divisão dos componentes;
a comunicação entre eles e a capacidade de escalabilidade do sistema;
etc..

A **engenharia de software** abrange:
- os *princípios*,estabelecem o que devemos respeitar para desenvolver um software de qualidade, como SOLID, DRY, KISS, Encapsulamento, etc...;
- *métodos* eles estabelecem como determinada atividade deve ser realizada como TDD, Modelagem UML, Análise de Requisitos, etc...;
- *processos* de atividades relacionadas, organizadas para alcançar determinado objetivo, como Levantamento de requisitos, Planejamento, Arquitetura e design, Implementação, Testes, Implantação, Manutenção e evolução
- *práticas* empregados durante todo o ciclo de vida do software, refatoração, code review, integracao continua, etc...;

Ambas precisam atuar em conjunto, pois a arquitetura estabelece as diretrizes estruturais e técnicas do sistema, enquanto a engenharia fornece os processos e as práticas necessários para implementar, validar e manter essas decisões, garantindo a qualidade, a confiabilidade e a evolução do software.

---

## Questão 2

Existe uma disciplina chamada Engenharia de Software, mas não existe uma chamada
Arquitetura de Software. Explique por que isso acontece e em que momentos do curso a
arquitetura passa a ser estudada.

**Resposta:**

A disciplina de Engenharia de Software existe de forma independente porque possui uma abrangência maior, sendo a arquitetura de software uma de suas áreas de conhecimento. Os conceitos arquiteturais são estudados progressivamente ao longo do curso, em disciplinas que abordam modelagem de sistemas, bancos de dados, desenvolvimento web, redes de computadores, computação em nuvem e arquitetura de soluções. À medida que o aluno adquire conhecimentos técnicos, torna-se capaz de tomar decisões arquiteturais mais complexas e aplicá-las em projetos que exigem a integração desses conhecimentos.

---

## Questão 3

Explique o conceito de custo de reversão e por que as decisões arquiteturais são as mais
difíceis de desfazer. Apresente um exemplo de decisão fácil de reverter e um de decisão
difícil de reverter, justificando a diferença.

**Resposta:**

O custo de reversão representa o tempo, o esforço e os recursos necessários para desfazer ou modificar uma decisão tomada durante o desenvolvimento de um software. As decisões arquiteturais tendem a apresentar um elevado custo de reversão, pois definem a estrutura fundamental do sistema e estabelecem dependências entre seus componentes. Um exemplo de decisão fácil de reverter é a alteração da cor de um botão, pois seu impacto é localizado. Em contrapartida, a substituição de um banco de dados relacional por um não relacional é uma decisão difícil de reverter, pois pode exigir a remodelagem dos dados, a reestruturação do código e a adaptação de diversos componentes do sistema.

O que determina o custo de reversão não é apenas a complexidade da decisão, mas principalmente a extensão das dependências e dos impactos decorrentes de sua alteração.

---

## Questão 4

Com o uso de IA, o profissional passa a escrever menos código. Quais competências ganham
importância nesse cenário e por quê? Avalie criticamente a afirmação "a IA vai nivelar o
conhecimento entre os profissionais".

**Resposta:**

Com a utilização da inteligência artificial, competências como pensamento crítico, resolução de problemas, arquitetura de software, conhecimento técnico, comunicação e capacidade de tomada de decisões tornam-se cada vez mais relevantes. Isso ocorre porque o profissional passa a dedicar menos tempo à implementação manual e mais tempo ao planejamento, à análise e à validação das soluções.

A afirmação de que a IA nivelará o conhecimento entre os profissionais é parcialmente verdadeira, pois ela democratiza o acesso à informação, mas não iguala a capacidade de compreensão, interpretação e aplicação desse conhecimento. Profissionais com fundamentos técnicos sólidos tendem a utilizar a inteligência artificial de maneira mais criteriosa e eficiente.

---

## Questão 5

Descreva as responsabilidades do Tech Lead e do PO e explique onde elas podem entrar em
conflito. Em seguida, explique por que o conhecimento do domínio do cliente (DDD) e a
escrita de uma especificação (spec) são tão importantes para quem trabalha com IA.

**Resposta:**

O Tech Lead é responsável pela liderança técnica da equipe, orientando as decisões arquiteturais, a qualidade do código e a sustentabilidade do software. O Product Owner é responsável por maximizar o valor do produto, priorizando funcionalidades conforme as necessidades dos clientes e os objetivos do negócio. Essas responsabilidades podem entrar em conflito quando as demandas comerciais e os prazos de entrega comprometem a qualidade ou a viabilidade técnica do sistema.

O conhecimento do domínio do cliente, abordado pelo DDD, é fundamental para compreender as regras de negócio e orientar a inteligência artificial na geração de soluções adequadas. A escrita de uma especificação, por sua vez, permite transmitir essas necessidades de maneira clara, estruturada e objetiva, reduzindo ambiguidades, interpretações equivocadas e retrabalho.

A IA pode implementar uma solução, mas cabe ao profissional compreender o problema, especificar o comportamento esperado e validar a qualidade do resultado.

---

## Questão 6

Defina MVP, estimativa de prazo e escalabilidade e explique como cada um influencia as
decisões de arquitetura. Escolha uma abordagem do repertório de arquitetura vista em aula
(EDA, DDD ou SDD) e diga em que tipo de problema você a aplicaria.

**Resposta:**

O MVP é uma versão inicial do produto que contém as funcionalidades essenciais para validar sua viabilidade, influenciando a adoção de uma arquitetura inicialmente mais simples. A estimativa de prazo corresponde à previsão do tempo necessário para desenvolver e entregar o software, influenciando a escolha das tecnologias e a complexidade arquitetural. A escalabilidade é a capacidade de um sistema suportar o crescimento da demanda, influenciando sua estrutura e infraestrutura.

Dentre as abordagens arquiteturais, eu utilizaria a EDA (Event-Driven Architecture) em um sistema de agendamentos, no qual a confirmação de um agendamento desencadearia eventos consumidos por diferentes serviços, como notificações, atualização de calendário e auditoria. Essa abordagem favorece o desacoplamento entre os componentes, a escalabilidade e a manutenção do sistema.
