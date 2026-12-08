# TF 15 · Revisão (simulado)

Nome: Rodrigo Campeoti
RA: 6326012
GitHub: https://github.com/campeoti

> Resolva **sem consultar** (é treino para a prova, que é escrita no papel). Nas objetivas, escreva a **letra** da alternativa que você escolheu. Nas dissertativas, escreva em **texto corrido, com as suas palavras** (nas contas, mostre o raciocínio). Apague as linhas entre parênteses ao responder. Não altere os enunciados.

---

## Parte 1 · Questões objetivas

### Questão 1

Sobre a relação entre classe e objeto em Python, é correto afirmar que:

A) O objeto é o molde, e a classe é o dado criado a partir dele.

B) Cada classe só pode gerar um objeto, e por isso `ana` e `bruno` precisam de classes diferentes.

C) A classe é o molde que define propriedades e métodos, e o objeto (instância) é o dado criado a partir dele, com os seus próprios valores.

D) Classe e objeto são sinônimos: a diferença é só o nome usado em cada linguagem.

E) O objeto só existe depois de criar uma `struct` em C, porque o Python não tem classes.

**Sua resposta:** C

### Questão 2

Em `ana.adicionar_nota(8)`, qual é o papel do parâmetro `self` dentro do método?

A) Ele guarda o valor 8 que foi passado na chamada.

B) Ele aponta para o próprio objeto que chamou o método (`ana`), e por isso `self.notas` é a lista da Ana e não a de outro aluno.

C) Ele é uma palavra reservada que cria uma nova classe a cada chamada.

D) Ele aponta sempre para o primeiro objeto criado da classe.

E) Ele só é necessário em métodos que não têm retorno.

**Sua resposta:** B

### Questão 3

Sobre o encapsulamento, é correto afirmar que:

A) É a técnica de deixar todos os dados públicos para que qualquer classe possa alterá-los.

B) É o mesmo que herança: a classe filha recebe tudo o que a mãe tem.

C) Serve para que o mesmo método se comporte de formas diferentes conforme o objeto que responde.

D) Agrupa os dados e os métodos que trabalham com eles e controla o acesso: o detalhe interno fica privado, o serviço fica público, e a classe pode mudar por dentro sem quebrar quem a usa.

E) Só faz sentido quando existe uma interface, e sem ela nenhum dado pode ficar privado.

**Sua resposta:** D

### Questão 4

A classe `Filha` herda de `Mae` e sobrescreve o método `falar()`: o da `Mae` devolve "Mae" e o da `Filha` devolve "Filha". Um laço percorre a lista `[Mae(), Filha()]` e chama `falar()` em cada objeto. Qual é a saída e qual pilar ela ilustra?

A) `Mae` e depois `Filha`, polimorfismo: a mesma chamada `falar()` produz comportamentos diferentes conforme o objeto que responde.

B) `Mae` e depois `Mae`, herança: a filha não pode alterar métodos da mãe.

C) `Filha` e depois `Filha`, encapsulamento: o método da filha esconde o da mãe.

D) `Mae` e depois `Filha`, encapsulamento: o método `falar` é privado.

E) `TypeError`, porque o Python não permite métodos com o mesmo nome em classes diferentes.

**Sua resposta:** A

### Questão 5

Uma `Turma` guarda um `Professor` e uma lista de `Aluno`. Sobre os relacionamentos e a herança, é correto afirmar que:

A) `Turma` deve herdar de `Professor`, porque os dois aparecem juntos no sistema.

B) A relação entre `Turma` e `Professor` é "é um", e por isso se usa herança.

C) A herança deve ser usada sempre que dois objetos se relacionam, para evitar repetir código.

D) O Python não permite que um objeto guarde outro objeto numa propriedade.

E) A relação entre `Turma` e `Professor` é "tem um" (composição ou associação), e a herança é reservada para a relação "é um", como `Arquivo` é um `Item`.

**Sua resposta:** E

### Questão 6

Uma pilha começa vazia e recebe, em ordem, as operações: empilhar 1, empilhar 2, empilhar 3, desempilhar, empilhar 4, desempilhar. Qual é o conteúdo final da pilha (da base para o topo) e por que a pilha segue essa ordem?

A) `[1, 2, 3]`, porque a pilha é FIFO.

B) `[1, 2]`, porque a pilha é LIFO: o último a entrar é o primeiro a sair (saíram o 3 e depois o 4).

C) `[4]`, porque desempilhar apaga tudo o que veio antes.

D) `[2, 3]`, porque a pilha remove sempre o primeiro elemento que entrou.

E) `[1, 4]`, porque o `desempilhar` retira o elemento do meio.

**Sua resposta:** B

### Questão 7

Um sistema precisa achar o cadastro de um aluno a partir do RA, entre milhões de registros, no menor número de passos. Qual estrutura nativa do Python é a mais adequada, e por quê?

A) A lista, porque a leitura por posição é O(1) e o RA funciona como posição.

B) A tupla, porque é imutável e portanto mais rápida para qualquer busca.

C) A lista ordenada, porque a busca por valor em lista é sempre O(1).

D) O dicionário, porque a busca por chave é O(1): a função de *hash* indica direto onde o valor está, sem percorrer os itens.

E) A pilha, porque o último cadastro inserido é sempre o procurado.

**Sua resposta:** D

### Questão 8

Duas variáveis, `a` e `b`, apontam para a mesma lista (`b = a`), e depois um item é acrescentado usando a variável `b`. O que se vê ao consultar `a`, e por quê?

A) `a` não muda, porque cada variável guarda uma cópia independente da lista.

B) `a` não muda, porque listas são tipos primitivos e primitivos são sempre copiados.

C) `a` também mostra o item novo: as duas variáveis guardam o mesmo endereço, e existe um só objeto (a lista) no heap.

D) `a` passa a ficar vazia, porque a lista foi movida para `b`.

E) O programa para com erro, porque duas variáveis não podem apontar para o mesmo objeto.

**Sua resposta:** C

### Questão 9

A linha `print(arquivo.pai.pai.pai.nome)` viola qual regra do Object Calisthenics, e qual é a correção?

A) A regra do **um ponto por linha** (Lei de Demeter): cada ponto a mais depende da estrutura interna de outro objeto; a correção é pedir ao vizinho direto, como `arquivo.disco()`.

B) A regra de **não usar `else`**; a correção é reescrever com `elif`.

C) A regra da **coleção de primeira classe**; a correção é trocar a lista por uma tupla.

D) A regra das **entidades pequenas**; a correção é aumentar a classe para ter mais variáveis.

E) A regra da **obsessão por primitivos**; a correção é trocar o nome por um número.

**Sua resposta:** A

### Questão 10

Qual reescrita elimina o `else` da função abaixo, seguindo o Object Calisthenics?
```python
def situacao(media):
    if media >= 6:
        resultado = "aprovado"
    else:
        resultado = "reprovado"
    return resultado
```

A) Trocar o `else` por `elif media < 6:`, mantendo a estrutura.

B) Aninhar o `if` dentro de outro `if`, para o `else` ficar implícito.

C) Criar uma segunda função só para o caso reprovado e chamar as duas em sequência.

D) Tirar o `return` e imprimir o resultado com `print`.

E) Definir o valor padrão antes do `if` (`resultado = "reprovado"`) e deixar o `if` só sobrescrever quando `media >= 6`, ou usar retornos antecipados.

**Sua resposta:** E

### Questão 11

Qual é a diferença entre `sudo apt update` e `sudo apt upgrade`, e em que ordem devem ser usados?

A) São sinônimos: ambos instalam as versões novas dos programas.

B) O `update` atualiza a lista (o catálogo) de pacotes disponíveis, sem alterar programas; o `upgrade` instala as versões novas dos pacotes já instalados. Primeiro `update`, depois `upgrade`.

C) O `upgrade` atualiza o catálogo, e o `update` instala as versões novas; a ordem é indiferente.

D) O `update` remove os pacotes antigos, e o `upgrade` baixa o Ubuntu inteiro de novo.

E) O `update` só funciona no Windows, e o `upgrade` só no Linux.

**Sua resposta:** B

### Questão 12

Ao executar `sudo apt install git`, o que o gerenciador de pacotes faz, e por que isso é melhor do que baixar tudo na mão?

A) Baixa só o programa `git` e deixa o usuário instalar manualmente as bibliotecas de que ele precisa.

B) Instala o `git` sem conferir versões, porque o catálogo não guarda nenhuma informação sobre dependências.

C) Substitui o kernel do sistema por uma versão compatível com o `git`.

D) Baixa o `git` e toda a sua árvore de dependências, nas versões que combinam, a partir de um repositório confiável, e guarda o registro para atualizar ou remover depois, sem sujeira.

E) Só funciona se antes for rodado `chmod 777` no diretório `/usr/bin`.

**Sua resposta:** D

### Questão 13

Um arquivo aparece no `ls -la` com as permissões `-rwxr-x---`. Qual é o modo numérico equivalente e quem pode fazer o quê?

A) `705`: o dono lê e executa, e o resto pode escrever.

B) `570`: o grupo tem tudo, e o dono não escreve.

C) `750`: o dono lê, escreve e executa (4+2+1=7); o grupo lê e executa (4+1=5); os outros não têm nenhuma permissão (0).

D) `755`: dono, grupo e outros leem e executam.

E) `640`: o dono lê e escreve, e o grupo só lê.

**Sua resposta:** C

### Questão 14

Um arquivo está com modo `644`. Depois de `chmod u+x arquivo`, qual é o novo modo, em número e em letras?

A) `744`, ou `rwxr--r--`: o dono ganhou o `x` (6+1=7), e grupo e outros ficaram como estavam.

B) `755`, ou `rwxr-xr-x`: todos ganharam o `x`.

C) `654`, ou `rw-r-xr--`: o grupo ganhou o `x`.

D) `645`, ou `rw-r--r-x`: os outros ganharam o `x`.

E) `444`, ou `r--r--r--`: o dono perdeu a escrita.

**Sua resposta:** A

### Questão 15

Depois de rodar um comando com `sudo`, os arquivos da pasta `projetos` ficaram com o root como dono, e o usuário `maria` não consegue editá-los. Qual comando devolve o dono e o grupo `maria` em tudo dentro da pasta?

A) `chmod -R maria:maria projetos`

B) `sudo chmod 600 projetos`

C) `sudo usermod -aG maria projetos`

D) `chown projetos maria:maria`

E) `sudo chown -R maria:maria projetos`

**Sua resposta:** E

### Questão 16

Um aluno clona direto o repositório do professor e tenta `git push` no `main`, mas o GitHub recusa com erro 403. Qual é a forma correta de contribuir, e qual é a diferença entre fork e clone?

A) Pedir a senha do professor; fork e clone são o mesmo comando com nomes diferentes.

B) Fazer um fork (copia o repositório do professor para a sua conta, no GitHub), clonar o seu fork, trabalhar em uma branch própria e abrir um Pull Request; o fork acontece no GitHub entre contas, e o clone, entre o GitHub e a máquina.

C) Apagar a pasta e clonar de novo até o push ser aceito.

D) Usar `git push --force`, que ignora a permissão do repositório.

E) Fazer `git pull` no `main` do professor, que envia as alterações em vez de baixá-las.

**Sua resposta:** B

### Questão 17

Sobre o Pull Request (PR), é correto afirmar que:

A) É um comando do Git, o `git pull-request`, que envia o código direto ao `main` do professor.

B) É o mesmo que o `git merge`: ele junta os galhos assim que é aberto.

C) É o `git clone` de um repositório que não é seu.

D) É um recurso do GitHub, e não do Git: um pedido para que o dono do repositório puxe o seu galho; não altera nada sozinho, e os novos commits enviados ao mesmo galho entram no mesmo PR.

E) É criado automaticamente pelo `git push` em qualquer repositório.

**Sua resposta:** D

### Questão 18

Quais são os papéis dos remotes `origin` e `upstream` em um repositório clonado a partir de um fork, e qual comando traz as aulas novas do professor sem criar commit de merge?

A) `origin` é o professor e `upstream` é o seu fork; o comando é `git push --force upstream main`.

B) Os dois apontam para o seu fork; o comando é `git clone upstream`.

C) `origin` é o seu fork (onde se escreve, com `push`) e `upstream` é o repositório do professor (de onde se lê, com `pull`); o comando é `git pull --ff-only upstream main`.

D) `origin` é a sua máquina e `upstream` é o GitHub; o comando é `git fork upstream`.

E) Os dois apontam para o professor; o comando é `git remote remove origin`.

**Sua resposta:** C

### Questão 19

Sobre stack e heap, e sobre primitivos e referências, é correto afirmar que:

A) O heap guarda os frames das chamadas de função, e a stack guarda os objetos de vida longa.

B) A stack e o heap são a mesma região de memória, com nomes diferentes em cada linguagem.

C) Uma referência guarda o valor do objeto dentro da própria variável, e por isso `b = a` copia o objeto inteiro.

D) O heap da memória é a estrutura de dados *heap* (árvore de prioridade), usada para organizar a stack.

E) A stack guarda os frames das chamadas (parâmetros e variáveis locais) e o frame some quando a função retorna; o heap guarda os objetos, acessados por endereço, e uma referência é uma variável na stack que guarda o endereço de um objeto no heap.

**Sua resposta:** E

### Questão 20

Considere o código:
```python
def soma(n):
    if n == 0:
        return 0
    return n + soma(n - 1)
print(soma(3))
```
Qual é a relação entre a call stack e a estrutura de dados pilha, e em que ordem as chamadas terminam?

A) Cada chamada empilha um frame e cada retorno desempilha: a regra é LIFO, então as chamadas entram na ordem `soma(3)`, `soma(2)`, `soma(1)`, `soma(0)` e terminam no inverso, `soma(0)` primeiro, e o resultado é 6.

B) A call stack é uma fila (FIFO): `soma(3)` termina primeiro e `soma(0)` por último.

C) A call stack não tem relação com a pilha, porque funções ficam no heap, e as chamadas terminam em ordem aleatória.

D) Todas as chamadas terminam ao mesmo tempo, porque o Python executa a recursão em paralelo.

E) Sem o `if n == 0`, a pilha esvaziaria sozinha e o resultado seria 0.

**Sua resposta:** A

---

## Parte 2 · Questões dissertativas

### Dissertativa 1

Explique os três pilares da orientação a objetos e dê um exemplo de cada.

**Sua resposta:**

Os tres pilares sao encapsulamento, heranca e polimorfismo. O encapsulamento junta os dados e os metodos que mexem neles na mesma classe e esconde o que e detalhe interno, deixando publico so o servico; por exemplo, uma ContaBancaria com o saldo privado, que so muda pelos metodos depositar e sacar, e o sacar confere se tem saldo antes. A heranca e quando uma classe filha recebe o que a mae tem e pode acrescentar ou mudar, usada na relacao "e um"; por exemplo, Arquivo e Pasta herdam de Item e os dois ja tem nome e pai sem repetir codigo. O polimorfismo e a mesma chamada ter comportamentos diferentes conforme o objeto que responde; por exemplo, uma lista com Cachorro e Gato onde o laco chama falar() em cada um e um late e o outro mia, sem o laco precisar saber qual e qual.

### Dissertativa 2

Compare pilha e fila: regra, comandos, um exemplo de cada e o custo das operações.

**Sua resposta:**

A pilha segue a regra LIFO, o ultimo a entrar e o primeiro a sair, e os comandos sao empilhar (push) e desempilhar (pop), sempre no topo. Um exemplo e o ctrl+z do editor, que desfaz primeiro a ultima coisa feita, ou a propria call stack das funcoes. A fila segue a regra FIFO, o primeiro a entrar e o primeiro a sair, e os comandos sao enfileirar (no fim) e desenfileirar (no comeco). Um exemplo e a fila de impressao, onde o primeiro documento enviado sai primeiro. Nas duas o custo de colocar e tirar e O(1), porque so mexe numa ponta. So tem um cuidado: se a fila for feita com lista do Python, tirar do comeco com pop(0) vira O(n), porque todos os itens andam uma posicao, por isso se usa o deque.

### Dissertativa 3

Por que se roda `apt update` antes de `apt upgrade`, e como o `apt` sabe que um pacote mudou sem abrir cada programa?

**Sua resposta:**

O apt update baixa a lista atualizada dos pacotes que existem nos repositorios, com as versoes de cada um, mas nao instala nada. O apt upgrade usa essa lista pra saber o que tem versao nova e instalar. Se rodar o upgrade sem o update antes, ele compara com uma lista velha e pode achar que esta tudo atualizado ou tentar baixar uma versao que nem existe mais. O apt sabe que um pacote mudou sem abrir os programas porque ele guarda um registro de cada pacote instalado com a versao; ai ele so compara a versao instalada com a versao que veio no catalogo, e se a do catalogo for maior o pacote entra no upgrade.

### Dissertativa 4

Um arquivo `rw-r--r--` precisa virar um script que o **dono** e o **grupo** executam, e do qual os **outros** não podem nem ler. Dê o modo final em número e dois comandos `chmod` possíveis.

**Sua resposta:**

O arquivo rw-r--r-- esta em 644. O dono precisa ler, escrever e executar (4+2+1=7), o grupo precisa ler e executar (4+1=5) e os outros nao podem nada (0), entao o modo final e 750, ou rwxr-x---. Um comando possivel e o numerico: chmod 750 arquivo. Outro e o simbolico, que mexe so no que muda: chmod u+x,g+x,o-r arquivo (o dono ganha o x, o grupo ganha o x e os outros perdem o r).

### Dissertativa 5

Explique o caminho do fork ao Pull Request e diga por que não se dá `push` direto no repositório do professor.

**Sua resposta:**

Primeiro se faz o fork no site do GitHub, que copia o repositorio do professor pra minha conta. Depois clono o meu fork pra maquina (ele vira o origin) e adiciono o repositorio do professor como upstream, pra conseguir puxar as aulas novas com git pull --ff-only upstream main. Pra cada trabalho crio uma branch propria, faco o commit e dou push pro origin, que e o meu fork. Por ultimo abro o Pull Request no site, pedindo pro professor puxar a minha branch pro main dele. Nao se da push direto no repositorio do professor porque eu nao tenho permissao de escrita nele (por isso aparece o erro 403), e mesmo que tivesse, varios alunos mexendo no mesmo main iam baguncar e apagar o trabalho um do outro. Com o PR o dono revisa antes e decide o que entra.

### Dissertativa 6

O trecho abaixo viola uma regra do Object Calisthenics. Diga qual e explique, em palavras, como corrigir (não é preciso reescrever o código).

```python
def liberar(existe, pago):
    if existe:
        if pago:
            return "liberado"
    return "negado"
```


**Sua resposta:**

O trecho viola a regra de um nivel de indentacao por metodo, porque tem um if dentro de outro if (o comeco de um hadouken). Pra corrigir eu usaria o fail first com retorno antecipado: primeiro testo o caso de erro, se nao existe ja devolve negado; depois, se nao esta pago, tambem devolve negado; e no fim, quando passou pelas duas checagens, devolve liberado. Assim fica tudo num nivel so e fica mais facil de ler. Outra forma e juntar as duas condicoes num if so com and.

### Dissertativa 7

Explique a diferença entre stack e heap, onde ficam um primitivo e uma referência, e como a call stack se liga à estrutura de dados pilha.

**Sua resposta:**

A stack e a parte da memoria onde ficam os frames das chamadas de funcao, com os parametros e as variaveis locais; quando a funcao retorna, o frame dela some. O heap e onde ficam os objetos, que vivem mais tempo e sao acessados pelo endereco. Um primitivo, como um numero inteiro numa linguagem como C ou Java, fica guardado direto na variavel, na stack. Uma referencia tambem e uma variavel na stack, mas o que ela guarda e o endereco do objeto que esta no heap; por isso b = a nao copia a lista, as duas variaveis apontam pro mesmo objeto. A call stack se liga a pilha porque funciona do mesmo jeito, LIFO: cada chamada empilha um frame e cada retorno desempilha, entao a ultima funcao chamada e a primeira a terminar, como na recursao da soma, em que soma(0) termina primeiro.
