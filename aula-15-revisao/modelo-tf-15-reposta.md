# TF 15 · Revisão (simulado)

Nome: Riand do Prado Oliveira
RA: 6326066
GitHub: (link do seu perfil, ex.: https://github.com/rianprado747-lab

> Resolva **sem consultar** (é treino para a prova, que é escrita no papel). Nas objetivas, escreva a **letra** da alternativa que você escolheu. Nas dissertativas, escreva em **texto corrido, com as suas palavras** (nas contas, mostre o raciocínio). Apague as linhas entre parênteses ao responder. Não altere os enunciados.

---

## Parte 1 · Questões objetivas

### Questão 1

Sobre a relação entre classe e objeto em Python, é correto afirmar que:

A) O objeto é o molde, e a classe é o dado criado a partir dele.

B) Cada classe só pode gerar um objeto, e por isso `ana` e `bruno` precisam de classes diferentes.

__C) A classe é o molde que define propriedades e métodos, e o objeto (instância) é o dado criado a partir dele, com os seus próprios valores.__

D) Classe e objeto são sinônimos: a diferença é só o nome usado em cada linguagem.

E) O objeto só existe depois de criar uma `struct` em C, porque o Python não tem classes.

**Sua resposta:** C

### Questão 2

Em `ana.adicionar_nota(8)`, qual é o papel do parâmetro `self` dentro do método?

A) Ele guarda o valor 8 que foi passado na chamada.

__B) Ele aponta para o próprio objeto que chamou o método (`ana`), e por isso `self.notas` é a lista da Ana e não a de outro aluno.__

C) Ele é uma palavra reservada que cria uma nova classe a cada chamada.

D) Ele aponta sempre para o primeiro objeto criado da classe.

E) Ele só é necessário em métodos que não têm retorno.

**Sua resposta:** B

### Questão 3

Sobre o encapsulamento, é correto afirmar que:

A) É a técnica de deixar todos os dados públicos para que qualquer classe possa alterá-los.

B) É o mesmo que herança: a classe filha recebe tudo o que a mãe tem.

C) Serve para que o mesmo método se comporte de formas diferentes conforme o objeto que responde.

__D) Agrupa os dados e os métodos que trabalham com eles e controla o acesso: o detalhe interno fica privado, o serviço fica público, e a classe pode mudar por dentro sem quebrar quem a usa.__

E) Só faz sentido quando existe uma interface, e sem ela nenhum dado pode ficar privado.

**Sua resposta:** D

### Questão 4

A classe `Filha` herda de `Mae` e sobrescreve o método `falar()`: o da `Mae` devolve "Mae" e o da `Filha` devolve "Filha". Um laço percorre a lista `[Mae(), Filha()]` e chama `falar()` em cada objeto. Qual é a saída e qual pilar ela ilustra?

A) __`Mae` e depois `Filha`, polimorfismo: a mesma chamada `falar()` produz comportamentos diferentes conforme o objeto que responde.__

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

E) __A relação entre `Turma` e `Professor` é "tem um" (composição ou associação), e a herança é reservada para a relação "é um", como `Arquivo` é um `Item`.__

**Sua resposta:** E

### Questão 6

Uma pilha começa vazia e recebe, em ordem, as operações: empilhar 1, empilhar 2, empilhar 3, desempilhar, empilhar 4, desempilhar. Qual é o conteúdo final da pilha (da base para o topo) e por que a pilha segue essa ordem?

A) `[1, 2, 3]`, porque a pilha é FIFO.

B) __`[1, 2]`, porque a pilha é LIFO: o último a entrar é o primeiro a sair (saíram o 3 e depois o 4).__

C) `[4]`, porque desempilhar apaga tudo o que veio antes.

D) `[2, 3]`, porque a pilha remove sempre o primeiro elemento que entrou.

E) `[1, 4]`, porque o `desempilhar` retira o elemento do meio.

**Sua resposta:** B

### Questão 7

Um sistema precisa achar o cadastro de um aluno a partir do RA, entre milhões de registros, no menor número de passos. Qual estrutura nativa do Python é a mais adequada, e por quê?

A) A lista, porque a leitura por posição é O(1) e o RA funciona como posição.

B) A tupla, porque é imutável e portanto mais rápida para qualquer busca.

C) A lista ordenada, porque a busca por valor em lista é sempre O(1).

D) __O dicionário, porque a busca por chave é O(1): a função de *hash* indica direto onde o valor está, sem percorrer os itens.__

E) A pilha, porque o último cadastro inserido é sempre o procurado.

**Sua resposta:** D

### Questão 8

Duas variáveis, `a` e `b`, apontam para a mesma lista (`b = a`), e depois um item é acrescentado usando a variável `b`. O que se vê ao consultar `a`, e por quê?

A) `a` não muda, porque cada variável guarda uma cópia independente da lista.

B) `a` não muda, porque listas são tipos primitivos e primitivos são sempre copiados.

C) __`a` também mostra o item novo: as duas variáveis guardam o mesmo endereço, e existe um só objeto (a lista) no heap.__

D) `a` passa a ficar vazia, porque a lista foi movida para `b`.

E) O programa para com erro, porque duas variáveis não podem apontar para o mesmo objeto.

**Sua resposta:** C

### Questão 9

A linha `print(arquivo.pai.pai.pai.nome)` viola qual regra do Object Calisthenics, e qual é a correção?

A) __A regra do **um ponto por linha** (Lei de Demeter): cada ponto a mais depende da estrutura interna de outro objeto; a correção é pedir ao vizinho direto, como `arquivo.disco()`.__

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

E) __Definir o valor padrão antes do `if` (`resultado = "reprovado"`) e deixar o `if` só sobrescrever quando `media >= 6`, ou usar retornos antecipados.__

**Sua resposta:** E

### Questão 11

Qual é a diferença entre `sudo apt update` e `sudo apt upgrade`, e em que ordem devem ser usados?

A) São sinônimos: ambos instalam as versões novas dos programas.

B) __O `update` atualiza a lista (o catálogo) de pacotes disponíveis, sem alterar programas; o `upgrade` instala as versões novas dos pacotes já instalados. Primeiro `update`, depois `upgrade`.__

C) O `upgrade` atualiza o catálogo, e o `update` instala as versões novas; a ordem é indiferente.

D) O `update` remove os pacotes antigos, e o `upgrade` baixa o Ubuntu inteiro de novo.

E) O `update` só funciona no Windows, e o `upgrade` só no Linux.

**Sua resposta:** B

### Questão 12

Ao executar `sudo apt install git`, o que o gerenciador de pacotes faz, e por que isso é melhor do que baixar tudo na mão?

A) Baixa só o programa `git` e deixa o usuário instalar manualmente as bibliotecas de que ele precisa.

B) Instala o `git` sem conferir versões, porque o catálogo não guarda nenhuma informação sobre dependências.

C) Substitui o kernel do sistema por uma versão compatível com o `git`.

D) __Baixa o `git` e toda a sua árvore de dependências, nas versões que combinam, a partir de um repositório confiável, e guarda o registro para atualizar ou remover depois, sem sujeira.__

E) Só funciona se antes for rodado `chmod 777` no diretório `/usr/bin`.

**Sua resposta:** D

### Questão 13

Um arquivo aparece no `ls -la` com as permissões `-rwxr-x---`. Qual é o modo numérico equivalente e quem pode fazer o quê?

A) `705`: o dono lê e executa, e o resto pode escrever.

B) `570`: o grupo tem tudo, e o dono não escreve.

C) __`750`: o dono lê, escreve e executa (4+2+1=7); o grupo lê e executa (4+1=5); os outros não têm nenhuma permissão (0).__

D) `755`: dono, grupo e outros leem e executam.

E) `640`: o dono lê e escreve, e o grupo só lê.

**Sua resposta:** C

### Questão 14

Um arquivo está com modo `644`. Depois de `chmod u+x arquivo`, qual é o novo modo, em número e em letras?

A) __`744`, ou `rwxr--r--`: o dono ganhou o `x` (6+1=7), e grupo e outros ficaram como estavam.__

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

E) __`sudo chown -R maria:maria projetos`__

**Sua resposta:** E

### Questão 16

Um aluno clona direto o repositório do professor e tenta `git push` no `main`, mas o GitHub recusa com erro 403. Qual é a forma correta de contribuir, e qual é a diferença entre fork e clone?

A) Pedir a senha do professor; fork e clone são o mesmo comando com nomes diferentes.

B) __Fazer um fork (copia o repositório do professor para a sua conta, no GitHub), clonar o seu fork, trabalhar em uma branch própria e abrir um Pull Request; o fork acontece no GitHub entre contas, e o clone, entre o GitHub e a máquina.__

C) Apagar a pasta e clonar de novo até o push ser aceito.

D) Usar `git push --force`, que ignora a permissão do repositório.

E) Fazer `git pull` no `main` do professor, que envia as alterações em vez de baixá-las.

**Sua resposta:** B

### Questão 17

Sobre o Pull Request (PR), é correto afirmar que:

A) É um comando do Git, o `git pull-request`, que envia o código direto ao `main` do professor.

B) É o mesmo que o `git merge`: ele junta os galhos assim que é aberto.

C) É o `git clone` de um repositório que não é seu.

D) __É um recurso do GitHub, e não do Git: um pedido para que o dono do repositório puxe o seu galho; não altera nada sozinho, e os novos commits enviados ao mesmo galho entram no mesmo PR.__

E) É criado automaticamente pelo `git push` em qualquer repositório.

**Sua resposta:** D

### Questão 18

Quais são os papéis dos remotes `origin` e `upstream` em um repositório clonado a partir de um fork, e qual comando traz as aulas novas do professor sem criar commit de merge?

A) `origin` é o professor e `upstream` é o seu fork; o comando é `git push --force upstream main`.

B) Os dois apontam para o seu fork; o comando é `git clone upstream`.

C) __`origin` é o seu fork (onde se escreve, com `push`) e `upstream` é o repositório do professor (de onde se lê, com `pull`); o comando é `git pull --ff-only upstream main`.__

D) `origin` é a sua máquina e `upstream` é o GitHub; o comando é `git fork upstream`.

E) Os dois apontam para o professor; o comando é `git remote remove origin`.

**Sua resposta:** C

### Questão 19

Sobre stack e heap, e sobre primitivos e referências, é correto afirmar que:

A) O heap guarda os frames das chamadas de função, e a stack guarda os objetos de vida longa.

B) A stack e o heap são a mesma região de memória, com nomes diferentes em cada linguagem.

C) Uma referência guarda o valor do objeto dentro da própria variável, e por isso `b = a` copia o objeto inteiro.

D) O heap da memória é a estrutura de dados *heap* (árvore de prioridade), usada para organizar a stack.

E) __A stack guarda os frames das chamadas (parâmetros e variáveis locais) e o frame some quando a função retorna; o heap guarda os objetos, acessados por endereço, e uma referência é uma variável na stack que guarda o endereço de um objeto no heap.__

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

A) __Cada chamada empilha um frame e cada retorno desempilha: a regra é LIFO, então as chamadas entram na ordem `soma(3)`, `soma(2)`, `soma(1)`, `soma(0)` e terminam no inverso, `soma(0)` primeiro, e o resultado é 6.__

B) A call stack é uma fila (FIFO): `soma(3)` termina primeiro e `soma(0)` por último.

C) A call stack não tem relação com a pilha, porque funções ficam no heap, e as chamadas terminam em ordem aleatória.

D) Todas as chamadas terminam ao mesmo tempo, porque o Python executa a recursão em paralelo.

E) Sem o `if n == 0`, a pilha esvaziaria sozinha e o resultado seria 0.

**Sua resposta:** A

---

## Parte 2 · Questões dissertativas

### Dissertativa 1

Explique os três pilares da orientação a objetos e dê um exemplo de cada.

**Sua resposta:** Os três pilares fundamentais da programação orientada a objetos são o encapsulamento, a herança e o polimorfismo. O encapsulamento consiste em proteger o estado interno de um objeto, ocultando seus atributos e expondo apenas métodos controlados para manipulá-los, como ocorre em uma classe ContaBancaria em que o saldo é privado e só pode ser alterado pelos métodos depositar() e sacar(). A herança permite que uma classe filha reaproveite atributos e comportamentos de uma classe mãe, estabelecendo uma relação de especialização, como uma classe Carro que herda características gerais de uma classe Veiculo. Já o polimorfismo é a capacidade de objetos de diferentes classes responderem de maneiras distintas a uma mesma chamada de método, como o método emitirSom() que, quando invocado em um objeto Cachorro, resulta em um latido e, em um objeto Gato, resulta em um miado.

### Dissertativa 2

Compare pilha e fila: regra, comandos, um exemplo de cada e o custo das operações.

**Sua resposta:**  pilha e a fila são estruturas de dados lineares que diferem principalmente na regra de acesso aos seus elementos. A pilha segue a política LIFO (Last In, First Out), na qual o último elemento inserido é o primeiro a ser removido, operando por meio dos comandos principais push (inserir no topo), pop (remover do topo) e peek ou top (consultar o topo), tendo como exemplo clássico o histórico do botão "voltar" de um navegador ou a função "desfazer" de um editor de texto. Em contrapartida, a fila adota a regra FIFO (First In, First Out), em que o primeiro elemento a entrar é o primeiro a sair, utilizando os comandos enqueue (inserir no final), dequeue (remover do início) e front (consultar o primeiro elemento), como acontece em um gerenciador de filas de impressão. Em implementações bem estruturadas (como listas encadeadas ou vetores circulares), todas essas operações básicas de inserção, remoção e consulta possuem custo de tempo constante, ou seja, $O(1)$.

### Dissertativa 3

Por que se roda `apt update` antes de `apt upgrade`, e como o `apt` sabe que um pacote mudou sem abrir cada programa?

**Sua resposta:** executa-se o comando apt update antes do apt upgrade porque o primeiro atualiza o índice local de pacotes do sistema, baixando dos repositórios remotos as listas mais recentes de versões disponíveis e suas dependências, enquanto o segundo efetivamente baixa e instala as novas versões com base nesse catálogo atualizado; sem o update, o upgrade consultaria informações desatualizadas e não saberia da existência de atualizações. O apt identifica que um pacote mudou sem precisar abrir ou inspecionar o código de cada programa porque ele consulta metadados leves nos arquivos de índice dos repositórios (como os arquivos Packages e Release), comparando o número de versão instalado localmente com o número de versão anunciado no repositório, além de verificar somas de verificação criptográficas (hashes como SHA-256) para garantir a integridade e detectar qualquer alteração.

### Dissertativa 4

Um arquivo `rw-r--r--` precisa virar um script que o **dono** e o **grupo** executam, e do qual os **outros** não podem nem ler. Dê o modo final em número e dois comandos `chmod` possíveis.

**Sua resposta:** O modo final em notação octal (numérica) para que o dono tenha permissão total de leitura, escrita e execução (rwx = 4+2+1 = 7), o grupo tenha permissão de leitura e execução (r-x = 4+0+1 = 5) e os outros não tenham nenhuma permissão (--- = 0+0+0 = 0) é 750. Partindo das permissões originais rw-r--r-- (644), dois comandos chmod possíveis para alcançar esse resultado são o modo absoluto chmod 750 arquivo.sh, que define exatamente todas as permissões de uma só vez, e o modo simbólico chmod u+x,g+x,o-r arquivo.sh, que adiciona a execução para o dono e para o grupo enquanto remove a leitura dos outros.

### Dissertativa 5

Explique o caminho do fork ao Pull Request e diga por que não se dá `push` direto no repositório do professor.

**Sua resposta:** O fluxo começa quando o aluno cria um fork, que é uma cópia remota do repositório original do professor para a sua própria conta no serviço de hospedagem (como o GitHub). Em seguida, o aluno faz o git clone desse seu fork para a máquina local, cria uma nova branch para desenvolver suas alterações, realiza os commits e envia as mudanças de volta para o seu próprio repositório remoto via git push. Com o código atualizado no fork, o aluno abre um Pull Request (PR), que é uma solicitação formal para que o professor revise e incorpore aquelas alterações no repositório original. Não se dá push direto no repositório do professor por questões de segurança, controle de acesso e governança: colaboradores externos não possuem permissão de escrita no projeto principal para evitar que código quebrado, não revisado ou malicioso sobrescreva diretamente a branch principal sem passar pela avaliação do mantenedor.

### Dissertativa 6

O trecho abaixo viola uma regra do Object Calisthenics. Diga qual e explique, em palavras, como corrigir (não é preciso reescrever o código).

```python
def liberar(existe, pago):
    if existe:
        if pago:
            return "liberado"
    return "negado"
```


**Sua resposta:** O trecho viola a regra número 1 do Object Calisthenics, que determina o uso de apenas um nível de indentação por método. No código apresentado, existe um bloco condicional (if pago:) aninhado dentro de outro bloco condicional (if existe:), criando dois níveis de indentação dentro da função liberar. Para corrigir esse problema, deve-se aplicar a técnica de retorno antecipado (early return ou cláusulas de guarda), invertendo as condições para verificar primeiro os casos de falha: se existe for falso, retorna-se imediatamente "negado"; na linha seguinte, no mesmo nível de indentação, verifica-se se pago é falso para também retornar "negado", deixando o retorno "liberado" no fluxo principal ao final da função.

### Dissertativa 7

Explique a diferença entre stack e heap, onde ficam um primitivo e uma referência, e como a call stack se liga à estrutura de dados pilha.

**Sua resposta:** A stack (pilha de execução) e o heap são duas regiões distintas da memória usadas durante a execução de um programa: a stack é uma área de memória rápida, organizada e de tamanho limitado que armazena dados temporários de curto prazo com gerenciamento automático (alocados e desalocados conforme funções são chamadas e encerradas), enquanto o heap é uma área maior e mais flexível destinada à alocação dinâmica de memória para objetos que precisam persistir por mais tempo ou cujo tamanho varia em tempo de execução. Em linguagens gerenciadas como Java ou C#, variáveis de tipos primitivos locais (como inteiros e booleanos) são armazenadas diretamente na stack, ao passo que os objetos em si ficam alocados no heap, mantendo-se na stack apenas a referência (o endereço de memória) que aponta para o local do objeto no heap. Essa região chamada call stack (pilha de chamadas) funciona exatamente sob a lógica da estrutura de dados pilha (LIFO): cada vez que uma função é invocada, um novo bloco chamado stack frame contendo seus parâmetros e variáveis locais é empilhado no topo (push), e assim que a função termina sua execução, seu frame é desempilhado (pop), devolvendo o controle exatamente para a função que a chamou anteriormente.
