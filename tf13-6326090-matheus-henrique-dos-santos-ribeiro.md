# TF 13 · Arquitetura de Software

Nome: Matheus Henrique dos Santos Ribeiro
RA: 6326090
GitHub: https://github.com/MatheusHsr1760

> Responda cada questão em texto corrido, de 5 a 10 linhas, com as suas palavras e
> fundamentando o que afirmar. Não copie o slide nem o briefing. Apague as linhas entre
> parênteses ao responder.

---

## Questão 1

Defina arquitetura de software e explique a diferença entre arquitetura e engenharia de
software. Por que as duas precisam andar juntas em um projeto?

**Resposta:**

Arquitetura de software é o conjunto de decisões estruturais de um sistema que são difíceis e caras de mudar depois de tomadas, como a divisão em módulos ou serviços, a definição de fronteiras, o banco de dados escolhido e onde residem as regras de negócio. Embora façam parte do mesmo espectro, a engenharia de software reúne os fundamentos e práticas do dia a dia para construir bem no presente (algoritmos, estruturas de dados, orientação a objetos, código limpo, Git e testes), enquanto a arquitetura aplica esses princípios em escolhas globais voltadas ao futuro do sistema. As duas precisam andar juntas porque, sem visão arquitetural, um código bem escrito vira uma estrutura acidental difícil de evoluir; já uma arquitetura sem boa engenharia vira apenas um diagrama que o código real não respeita.

---

## Questão 2

Existe uma disciplina chamada Engenharia de Software, mas não existe uma chamada
Arquitetura de Software. Explique por que isso acontece e em que momentos do curso a
arquitetura passa a ser estudada.

**Resposta:**

Não existe uma disciplina isolada de Arquitetura de Software logo no começo porque primeiro é necessário formar uma base técnica única e extensa que vale para qualquer área de ADS. Essa base — trabalhada em Engenharia de Software com terminal, Linux, Git, lógica, estruturas de dados, orientação a objetos, código limpo e trabalho em equipe — precisa vir antes para dar repertório real ao aluno. Além disso, a arquitetura não é uma coisa só: ela nasce dentro de cada área, com seus próprios trade-offs. Por isso, passa a ser estudada nas disciplinas seguintes, como Banco de Dados (modelagem, índices e consistência), Desenvolvimento Web (divisão entre front-end e back-end, camadas e APIs) e Infraestrutura (servidores, escala e disponibilidade), até que todas essas arquiteturas e engenharias se juntem na visão completa do sistema.

---

## Questão 3

Explique o conceito de custo de reversão e por que as decisões arquiteturais são as mais
difíceis de desfazer. Apresente um exemplo de decisão fácil de reverter e um de decisão
difícil de reverter, justificando a diferença.

**Resposta:**

Custo de reversão é o tempo, esforço e risco exigidos para voltar atrás em uma decisão técnica, sendo o critério central que separa escolhas rotineiras de escolhas arquiteturais. As decisões de arquitetura são as mais difíceis de desfazer porque formam a estrutura sobre a qual o resto do projeto se apoia, criando dependências no código, nos dados e na forma de trabalho da equipe. Um exemplo fácil de reverter é renomear uma variável ou refatorar uma função interna isolada: o impacto é restrito, leva minutos e oferece risco baixo. Já trocar o banco de dados principal ou separar um monólito em serviços após um ano em produção é muito difícil de reverter, pois envolve migrar dados reais sem perda, adaptar integrações e contratos entre módulos e mobilizar a equipe por meses.

---

## Questão 4

Com o uso de IA, o profissional passa a escrever menos código. Quais competências ganham
importância nesse cenário e por quê? Avalie criticamente a afirmação "a IA vai nivelar o
conhecimento entre os profissionais".

**Resposta:**

Com a IA automatizando boa parte da escrita de sintaxe e de código repetitivo, o trabalho humano se concentra onde o valor realmente está: compreender o problema do cliente, projetar a estrutura do sistema, especificar bem o que precisa ser feito e revisar criticamente o código gerado quanto a segurança, acoplamento e manutenção. Por isso, a ideia de que a IA vai nivelar o conhecimento não se confirma, pois acesso à ferramenta não é o mesmo que domínio técnico — assim como buscadores e planilhas não igualaram quem estuda de quem não estuda. Na prática, a IA multiplica o que cada profissional já sabe: quem tem base formula pedidos precisos e julga o resultado, enquanto quem não tem tende a atuar apenas como repassador de respostas, perdendo prática (ironia da automação) e aceitando erros ocultos.

---

## Questão 5

Descreva as responsabilidades do Tech Lead e do PO e explique onde elas podem entrar em
conflito. Em seguida, explique por que o conhecimento do domínio do cliente (DDD) e a
escrita de uma especificação (spec) são tão importantes para quem trabalha com IA.

**Resposta:**

O PO (Product Owner) cuida do "o quê" e do "por quê": ouve o cliente e o negócio, define prioridades, recorta o MVP e estabelece critérios de aceite para entregar valor. O Tech Lead cuida do "como": acompanha a equipe e o código, define arquitetura e padrões de engenharia, revisa entregas, destrava impedimentos e protege escolhas difíceis de mudar. Os papéis conflitam quando a pressão do negócio por velocidade e novas funcionalidades esbarra na necessidade técnica de evitar acoplamento, brechas ou soluções frágeis. Ao usar IA, entender o domínio com apoio do DDD (linguagem do negócio, contextos delimitados e regras centralizadas) e documentar tudo em uma spec clara com exemplos e critérios de aceite é essencial, pois a IA segue apenas o que está escrito; sem domínio e spec, ela produz código plausível porém errado, difícil de validar.

---

## Questão 6

Defina MVP, estimativa de prazo e escalabilidade e explique como cada um influencia as
decisões de arquitetura. Escolha uma abordagem do repertório de arquitetura vista em aula
(EDA, DDD ou SDD) e diga em que tipo de problema você a aplicaria.

**Resposta:**

MVP (Produto Mínimo Viável) é a menor versão funcional que já entrega valor real ao cliente e permite aprender com o uso, orientando a arquitetura a começar simples, sem complexidade precoce, mas com fronteiras bem organizadas. A estimativa de prazo é uma previsão em faixa que reconhece a incerteza inicial e considera testes, revisões e implantação; no equilíbrio entre prazo, escopo e qualidade, leva a recortar escopo em vez de sacrificar a arquitetura. Escalabilidade é a capacidade de o sistema sustentar o crescimento de usuários e carga sem perder desempenho, pedindo equilíbrio entre não otimizar cedo demais e não travar o crescimento futuro. Do repertório visto, eu aplicaria a EDA (Arquitetura Orientada a Eventos) em um e-commerce onde confirmar um pedido precisa acionar estoque, e-mail, faturamento e entrega de forma independente, desacoplando os serviços por eventos mesmo lidando com assincronia.
