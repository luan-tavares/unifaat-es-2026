# TF 15 · Revisão (simulado)

Nome: (seu nome completo)
RA: (seu RA)
GitHub: (link do seu perfil, ex.: https://github.com/maria-silva)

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

**Sua resposta: C** (uma letra, de A a E)

### Questão 2

Em `ana.adicionar_nota(8)`, qual é o papel do parâmetro `self` dentro do método?

A) Ele guarda o valor 8 que foi passado na chamada.

B) Ele aponta para o próprio objeto que chamou o método (`ana`), e por isso `self.notas` é a lista da Ana e não a de outro aluno.

C) Ele é uma palavra reservada que cria uma nova classe a cada chamada.

D) Ele aponta sempre para o primeiro objeto criado da classe.

E) Ele só é necessário em métodos que não têm retorno.

**Sua resposta: B** (uma letra, de A a E)

### Questão 3

Sobre o encapsulamento, é correto afirmar que:

A) É a técnica de deixar todos os dados públicos para que qualquer classe possa alterá-los.

B) É o mesmo que herança: a classe filha recebe tudo o que a mãe tem.

C) Serve para que o mesmo método se comporte de formas diferentes conforme o objeto que responde.

D) Agrupa os dados e os métodos que trabalham com eles e controla o acesso: o detalhe interno fica privado, o serviço fica público, e a classe pode mudar por dentro sem quebrar quem a usa.

E) Só faz sentido quando existe uma interface, e sem ela nenhum dado pode ficar privado.

**Sua resposta: D** (uma letra, de A a E)

### Questão 4

A classe `Filha` herda de `Mae` e sobrescreve o método `falar()`: o da `Mae` devolve "Mae" e o da `Filha` devolve "Filha". Um laço percorre a lista `[Mae(), Filha()]` e chama `falar()` em cada objeto. Qual é a saída e qual pilar ela ilustra?

A) `Mae` e depois `Filha`, polimorfismo: a mesma chamada `falar()` produz comportamentos diferentes conforme o objeto que responde.

B) `Mae` e depois `Mae`, herança: a filha não pode alterar métodos da mãe.

C) `Filha` e depois `Filha`, encapsulamento: o método da filha esconde o da mãe.

D) `Mae` e depois `Filha`, encapsulamento: o método `falar` é privado.

E) `TypeError`, porque o Python não permite métodos com o mesmo nome em classes diferentes.

**Sua resposta: A** (uma letra, de A a E)

### Questão 5

Uma `Turma` guarda um `Professor` e uma lista de `Aluno`. Sobre os relacionamentos e a herança, é correto afirmar que:

A) `Turma` deve herdar de `Professor`, porque os dois aparecem juntos no sistema.

B) A relação entre `Turma` e `Professor` é "é um", e por isso se usa herança.

C) A herança deve ser usada sempre que dois objetos se relacionam, para evitar repetir código.

D) O Python não permite que um objeto guarde outro objeto numa propriedade.

E) A relação entre `Turma` e `Professor` é "tem um" (composição ou associação), e a herança é reservada para a relação "é um", como `Arquivo` é um `Item`.

**Sua resposta: E** (uma letra, de A a E)

### Questão 6

Uma pilha começa vazia e recebe, em ordem, as operações: empilhar 1, empilhar 2, empilhar 3, desempilhar, empilhar 4, desempilhar. Qual é o conteúdo final da pilha (da base para o topo) e por que a pilha segue essa ordem?

A) `[1, 2, 3]`, porque a pilha é FIFO.

B) `[1, 2]`, porque a pilha é LIFO: o último a entrar é o primeiro a sair (saíram o 3 e depois o 4).

C) `[4]`, porque desempilhar apaga tudo o que veio antes.

D) `[2, 3]`, porque a pilha remove sempre o primeiro elemento que entrou.

E) `[1, 4]`, porque o `desempilhar` retira o elemento do meio.

**Sua resposta: B** (uma letra, de A a E)

### Questão 7

Um sistema precisa achar o cadastro de um aluno a partir do RA, entre milhões de registros, no menor número de passos. Qual estrutura nativa do Python é a mais adequada, e por quê?

A) A lista, porque a leitura por posição é O(1) e o RA funciona como posição.

B) A tupla, porque é imutável e portanto mais rápida para qualquer busca.

C) A lista ordenada, porque a busca por valor em lista é sempre O(1).

D) O dicionário, porque a busca por chave é O(1): a função de *hash* indica direto onde o valor está, sem percorrer os itens.

E) A pilha, porque o último cadastro inserido é sempre o procurado.

**Sua resposta: D** (uma letra, de A a E)

### Questão 8

Duas variáveis, `a` e `b`, apontam para a mesma lista (`b = a`), e depois um item é acrescentado usando a variável `b`. O que se vê ao consultar `a`, e por quê?

A) `a` não muda, porque cada variável guarda uma cópia independente da lista.

B) `a` não muda, porque listas são tipos primitivos e primitivos são sempre copiados.

C) `a` também mostra o item novo: as duas variáveis guardam o mesmo endereço, e existe um só objeto (a lista) no heap.

D) `a` passa a ficar vazia, porque a lista foi movida para `b`.

E) O programa para com erro, porque duas variáveis não podem apontar para o mesmo objeto.

**Sua resposta: C** (uma letra, de A a E)

### Questão 9

A linha `print(arquivo.pai.pai.pai.nome)` viola qual regra do Object Calisthenics, e qual é a correção?

A) A regra do **um ponto por linha** (Lei de Demeter): cada ponto a mais depende da estrutura interna de outro objeto; a correção é pedir ao vizinho direto, como `arquivo.disco()`.

B) A regra de **não usar `else`**; a correção é reescrever com `elif`.

C) A regra da **coleção de primeira classe**; a correção é trocar a lista por uma tupla.

D) A regra das **entidades pequenas**; a correção é aumentar a classe para ter mais variáveis.

E) A regra da **obsessão por primitivos**; a correção é trocar o nome por um número.

**Sua resposta: A** (uma letra, de A a E)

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

**Sua resposta: E** (uma letra, de A a E)

### Questão 11

Qual é a diferença entre `sudo apt update` e `sudo apt upgrade`, e em que ordem devem ser usados?

A) São sinônimos: ambos instalam as versões novas dos programas.

B) O `update` atualiza a lista (o catálogo) de pacotes disponíveis, sem alterar programas; o `upgrade` instala as versões novas dos pacotes já instalados. Primeiro `update`, depois `upgrade`.

C) O `upgrade` atualiza o catálogo, e o `update` instala as versões novas; a ordem é indiferente.

D) O `update` remove os pacotes antigos, e o `upgrade` baixa o Ubuntu inteiro de novo.

E) O `update` só funciona no Windows, e o `upgrade` só no Linux.

**Sua resposta: B** (uma letra, de A a E)

### Questão 12

Ao executar `sudo apt install git`, o que o gerenciador de pacotes faz, e por que isso é melhor do que baixar tudo na mão?

A) Baixa só o programa `git` e deixa o usuário instalar manualmente as bibliotecas de que ele precisa.

B) Instala o `git` sem conferir versões, porque o catálogo não guarda nenhuma informação sobre dependências.

C) Substitui o kernel do sistema por uma versão compatível com o `git`.

D) Baixa o `git` e toda a sua árvore de dependências, nas versões que combinam, a partir de um repositório confiável, e guarda o registro para atualizar ou remover depois, sem sujeira.

E) Só funciona se antes for rodado `chmod 777` no diretório `/usr/bin`.

**Sua resposta: D** (uma letra, de A a E)

### Questão 13

Um arquivo aparece no `ls -la` com as permissões `-rwxr-x---`. Qual é o modo numérico equivalente e quem pode fazer o quê?

A) `705`: o dono lê e executa, e o resto pode escrever.

B) `570`: o grupo tem tudo, e o dono não escreve.

C) `750`: o dono lê, escreve e executa (4+2+1=7); o grupo lê e executa (4+1=5); os outros não têm nenhuma permissão (0).

D) `755`: dono, grupo e outros leem e executam.

E) `640`: o dono lê e escreve, e o grupo só lê.

**Sua resposta: C** (uma letra, de A a E)

### Questão 14

Um arquivo está com modo `644`. Depois de `chmod u+x arquivo`, qual é o novo modo, em número e em letras?

A) `744`, ou `rwxr--r--`: o dono ganhou o `x` (6+1=7), e grupo e outros ficaram como estavam.

B) `755`, ou `rwxr-xr-x`: todos ganharam o `x`.

C) `654`, ou `rw-r-xr--`: o grupo ganhou o `x`.

D) `645`, ou `rw-r--r-x`: os outros ganharam o `x`.

E) `444`, ou `r--r--r--`: o dono perdeu a escrita.

**Sua resposta: A** (uma letra, de A a E)

### Questão 15

Depois de rodar um comando com `sudo`, os arquivos da pasta `projetos` ficaram com o root como dono, e o usuário `maria` não consegue editá-los. Qual comando devolve o dono e o grupo `maria` em tudo dentro da pasta?

A) `chmod -R maria:maria projetos`

B) `sudo chmod 600 projetos`

C) `sudo usermod -aG maria projetos`

D) `chown projetos maria:maria`

E) `sudo chown -R maria:maria projetos`

**Sua resposta: E** (uma letra, de A a E)

### Questão 16

Um aluno clona direto o repositório do professor e tenta `git push` no `main`, mas o GitHub recusa com erro 403. Qual é a forma correta de contribuir, e qual é a diferença entre fork e clone?

A) Pedir a senha do professor; fork e clone são o mesmo comando com nomes diferentes.

B) Fazer um fork (copia o repositório do professor para a sua conta, no GitHub), clonar o seu fork, trabalhar em uma branch própria e abrir um Pull Request; o fork acontece no GitHub entre contas, e o clone, entre o GitHub e a máquina.

C) Apagar a pasta e clonar de novo até o push ser aceito.

D) Usar `git push --force`, que ignora a permissão do repositório.

E) Fazer `git pull` no `main` do professor, que envia as alterações em vez de baixá-las.

**Sua resposta: B** (uma letra, de A a E)

### Questão 17

Sobre o Pull Request (PR), é correto afirmar que:

A) É um comando do Git, o `git pull-request`, que envia o código direto ao `main` do professor.

B) É o mesmo que o `git merge`: ele junta os galhos assim que é aberto.

C) É o `git clone` de um repositório que não é seu.

D) É um recurso do GitHub, e não do Git: um pedido para que o dono do repositório puxe o seu galho; não altera nada sozinho, e os novos commits enviados ao mesmo galho entram no mesmo PR.

E) É criado automaticamente pelo `git push` em qualquer repositório.

**Sua resposta: D** (uma letra, de A a E)

### Questão 18

Quais são os papéis dos remotes `origin` e `upstream` em um repositório clonado a partir de um fork, e qual comando traz as aulas novas do professor sem criar commit de merge?

A) `origin` é o professor e `upstream` é o seu fork; o comando é `git push --force upstream main`.

B) Os dois apontam para o seu fork; o comando é `git clone upstream`.

C) `origin` é o seu fork (onde se escreve, com `push`) e `upstream` é o repositório do professor (de onde se lê, com `pull`); o comando é `git pull --ff-only upstream main`.

D) `origin` é a sua máquina e `upstream` é o GitHub; o comando é `git fork upstream`.

E) Os dois apontam para o professor; o comando é `git remote remove origin`.

**Sua resposta: C** (uma letra, de A a E)

### Questão 19

Sobre stack e heap, e sobre primitivos e referências, é correto afirmar que:

A) O heap guarda os frames das chamadas de função, e a stack guarda os objetos de vida longa.

B) A stack e o heap são a mesma região de memória, com nomes diferentes em cada linguagem.

C) Uma referência guarda o valor do objeto dentro da própria variável, e por isso `b = a` copia o objeto inteiro.

D) O heap da memória é a estrutura de dados *heap* (árvore de prioridade), usada para organizar a stack.

E) A stack guarda os frames das chamadas (parâmetros e variáveis locais) e o frame some quando a função retorna; o heap guarda os objetos, acessados por endereço, e uma referência é uma variável na stack que guarda o endereço de um objeto no heap.

**Sua resposta: E** (uma letra, de A a E)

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

**Sua resposta: A** (uma letra, de A a E)

---

## Parte 2 · Questões dissertativas

### Dissertativa 1

Explique os três pilares da orientação a objetos e dê um exemplo de cada.

**Sua resposta:** O encapsulamento consiste em agrupar os atributos e métodos de uma classe, controlando o acesso aos seus dados e protegendo sua estrutura interna. Por exemplo, uma classe ContaBancaria pode possuir um atributo privado __saldo, que deve ser manipulado por meio dos métodos depositar() e sacar(), evitando alterações indevidas.

A herança permite que uma classe filha herde atributos e métodos de uma classe mãe, favorecendo a reutilização de código. Por exemplo, uma classe Gerente pode herdar da classe Funcionario os atributos nome e salario, acrescentando suas próprias características e funcionalidades.

O polimorfismo permite que uma mesma chamada de método apresente comportamentos diferentes conforme o objeto que a recebe. Por exemplo, as classes Cachorro e Gato podem herdar da classe Animal e sobrescrever o método emitir_som(), fazendo com que o cachorro lata e o gato mie, embora ambos sejam acionados pelo mesmo método.

### Dissertativa 2

Compare pilha e fila: regra, comandos, um exemplo de cada e o custo das operações.

**Sua resposta:** A pilha segue o princípio LIFO (Last In, First Out), ou seja, o último elemento a entrar é o primeiro a sair. Suas principais operações são push, que insere um elemento no topo; pop, que remove o elemento do topo; e peek, que consulta o elemento do topo sem removê-lo. Um exemplo é a pilha de chamadas de funções (Call Stack), na qual a última função chamada é a primeira a finalizar. Em Python, utilizando uma lista, a inserção com append() possui custo O(1) amortizado, enquanto a remoção com pop() no final e a consulta com pilha[-1] possuem custo O(1), considerando o custo usual da remoção.

A fila segue o princípio FIFO (First In, First Out), ou seja, o primeiro elemento a entrar é o primeiro a sair. Suas principais operações são enqueue, que insere um elemento no final da fila; dequeue, que remove o primeiro elemento; e peek, que consulta o primeiro elemento sem removê-lo. Um exemplo é uma fila de impressão, na qual os documentos são processados conforme a ordem de chegada. Em Python, utilizando deque, as operações de inserção com append(), remoção com popleft() e consulta com fila[0] possuem custo O(1). Entretanto, caso seja utilizada uma lista convencional, a remoção do primeiro elemento com pop(0) possui custo O(n), pois os demais elementos precisam ser deslocados.

### Dissertativa 3

Por que se roda `apt update` antes de `apt upgrade`, e como o `apt` sabe que um pacote mudou sem abrir cada programa?

**Sua resposta:** O comando apt update deve ser executado antes do apt upgrade porque ele atualiza o catálogo local de pacotes, obtendo dos repositórios remotos informações sobre as versões disponíveis, dependências e demais metadados. O comando apt upgrade, por sua vez, utiliza esse catálogo para identificar e instalar as atualizações dos pacotes já instalados no sistema.

O APT não precisa abrir ou executar cada programa para identificar se existe uma atualização, pois o sistema mantém um registro local dos pacotes instalados e de suas respectivas versões. Dessa forma, o gerenciador compara as versões instaladas com as versões disponíveis no catálogo atualizado. Caso exista uma versão mais recente e compatível com as dependências do sistema, o APT poderá baixá-la e instalá-la.

Portanto, executar o apt update antes do apt upgrade garante que o gerenciador utilize informações atualizadas, evitando que novas versões disponíveis nos repositórios sejam ignoradas por causa de um catálogo desatualizado.

### Dissertativa 4

Um arquivo `rw-r--r--` precisa virar um script que o **dono** e o **grupo** executam, e do qual os **outros** não podem nem ler. Dê o modo final em número e dois comandos `chmod` possíveis.

**Sua resposta:** O modo final deve ser 750, equivalente a rwxr-x---. O dono terá permissões de leitura, escrita e execução (4 + 2 + 1 = 7); o grupo terá permissões de leitura e execução (4 + 1 = 5); e os outros não terão nenhuma permissão (0).

Essa alteração pode ser realizada utilizando o modo numérico, com o comando chmod 750 arquivo, ou utilizando o modo simbólico, com o comando chmod ug+x,o-r arquivo, que adiciona a permissão de execução ao dono e ao grupo e remove a permissão de leitura dos outros, preservando as demais permissões existentes.

### Dissertativa 5

Explique o caminho do fork ao Pull Request e diga por que não se dá `push` direto no repositório do professor.

**Sua resposta:** Primeiramente, realiza-se um fork do repositório do professor, criando uma cópia vinculada ao repositório original na própria conta do GitHub. Em seguida, utiliza-se o comando git clone para obter uma cópia local desse fork. O remoto origin aponta para o fork do aluno, enquanto o remoto upstream deve ser configurado para apontar para o repositório original do professor.

Após clonar o repositório, cria-se uma branch própria com git switch -c nome-da-branch, na qual serão realizadas as alterações. Ao finalizar a atividade, utiliza-se git add para preparar as alterações, git commit para registrá-las no histórico local e git push para enviar os commits ao fork. Por fim, abre-se um Pull Request no GitHub, solicitando que o professor analise e integre as alterações à branch principal do seu repositório.

Não se realiza o push diretamente no repositório do professor porque o aluno normalmente não possui permissão de escrita. Além disso, o Pull Request permite que o professor revise, aprove ou solicite correções antes de integrar as alterações, preservando a integridade e a organização do repositório original.

### Dissertativa 6

O trecho abaixo viola uma regra do Object Calisthenics. Diga qual e explique, em palavras, como corrigir (não é preciso reescrever o código).

```python
def liberar(existe, pago):
    if existe:
        if pago:
            return "liberado"
    return "negado"
```


**Sua resposta:** O código viola a primeira regra do Object Calisthenics, que estabelece a utilização de apenas um nível de indentação por método. Isso ocorre porque existe uma estrutura condicional if dentro de outra.

Para corrigir essa violação, pode-se utilizar retornos antecipados (Early Returns), verificando inicialmente se o elemento não existe e, nesse caso, retornando "negado". Em seguida, verifica-se se o pagamento não foi realizado, retornando novamente "negado". Caso nenhuma dessas condições seja atendida, retorna-se "liberado".

Outra possibilidade seria combinar as duas condições em um único if, utilizando o operador lógico and. Ambas as soluções eliminam o aninhamento das estruturas condicionais, tornando o código mais simples, legível e de fácil manutenção.

### Dissertativa 7

Explique a diferença entre stack e heap, onde ficam um primitivo e uma referência, e como a call stack se liga à estrutura de dados pilha.

**Sua resposta:** A Stack (pilha) e o Heap são regiões de memória utilizadas durante a execução de um programa. A Stack está relacionada ao gerenciamento das chamadas de funções, armazenando seus frames, que contêm informações como parâmetros, variáveis locais e referências. Já o Heap é utilizado para a alocação dinâmica de objetos, que podem continuar existindo mesmo após o término da função que os criou.

Em linguagens que distinguem tipos primitivos de tipos por referência, uma variável primitiva local geralmente armazena seu próprio valor na Stack, enquanto uma variável de referência armazena o endereço de um objeto localizado no Heap. Entretanto, em Python, todos os valores são objetos, inclusive números inteiros, strings e booleanos, e as variáveis armazenam referências a esses objetos. A localização física dessas referências depende da implementação da linguagem.

A Call Stack (pilha de chamadas) está diretamente relacionada à estrutura de dados pilha, pois segue o princípio LIFO (Last In, First Out), ou seja, o último elemento a entrar é o primeiro a sair. Quando uma função é chamada, seu frame é empilhado e, quando sua execução termina, ele é desempilhado. Portanto, quando uma função chama outra, a última função chamada deve terminar antes que a função anterior possa prosseguir com sua execução.