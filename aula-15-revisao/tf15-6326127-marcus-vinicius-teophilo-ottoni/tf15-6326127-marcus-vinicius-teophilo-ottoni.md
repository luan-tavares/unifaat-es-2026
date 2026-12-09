# TF 15 · Revisão (simulado)

Nome: Marcus Vinícius Teophilo Ottoni
RA: 6326127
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

**Sua resposta:** C

### Questão 2

Em `ana.adicionar_nota(8)`, qual é o papel do parâmetro `self` dentro do método?

A) Ele guarda o valor 8 que foi passado na chamada.

B) Ele aponta para o próprio objeto que chamou o método (`ana`), e por isso `self.notas` é a lista da Ana e não a de outro aluno.

C) Ele é uma palavra reservada que cria uma nova classe a cada chamada.

D) Ele aponta sempre para o primeiro objeto criado da classe.

E) Ele só é necessário em métodos que não têm retorno.

**Sua resposta:** C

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
Encapsulamento

Consiste em proteger os dados internos de um objeto, escondendo como ele funciona por dentro e expondo apenas o que é necessário para o uso externo. Isso evita que outras partes do código alterem informações sensíveis de forma incorreta.
    Exemplo: Em uma classe ContaBancaria, o atributo saldo fica privado para que ninguém possa mudá-lo diretamente com um simples conta.saldo = 1000000. Em vez disso, o sistema libera apenas métodos seguros, como depositar(valor) e sacar(valor), que validam se a operação é permitida antes de alterar o saldo.

Herança

Permite que uma nova classe (classe filha) aproveite atributos e comportamentos de uma classe já existente (classe mãe). O objetivo principal é reaproveitar código e criar uma hierarquia lógica entre elementos parecidos.
    Exemplo: Você cria uma classe geral Veiculo com atributos como marca e ano, além do método ligar(). Depois, cria as classes Carro e Moto herdando de Veiculo. Ambas já nascem sabendo ligar e guardando marca e ano, restando programar apenas o que é exclusivo de cada uma, como abrir_porta_malas() no carro ou empinar() na moto.

Polimorfismo

Significa "muitas formas" e permite que objetos de classes diferentes respondam ao mesmo comando (método) de maneiras específicas. Isso torna o código flexível, pois você pode tratar diferentes objetos de forma padronizada.
    Exemplo: Imagine uma classe base Animal com o método emitir_som(). As classes filhas Cachorro, Gato e Vaca herdam esse método, mas cada uma implementa seu próprio comportamento. Quando o sistema chama animal.emitir_som(), o cachorro late, o gato mia e a vaca muge, mesmo que o comando chamado seja exatamente o mesmo.

### Dissertativa 2

Compare pilha e fila: regra, comandos, um exemplo de cada e o custo das operações.

**Sua resposta:** A pilha segue a regra LIFO (Last In, First Out), onde o último elemento inserido é sempre o primeiro a ser removido, funcionando como uma pilha de pratos. Os comandos principais dessa estrutura são o push para colocar um item no topo, o pop para retirar o item do topo e o peek (ou top) para apenas olhar qual elemento está em cima sem removê-lo. Um exemplo clássico do uso de pilha é o recurso de desfazer (Ctrl + Z) em editores de texto, que reverte exatamente a última alteração feita pelo usuário.
A fila obedece à regra FIFO (First In, First Out), na qual o primeiro elemento a entrar é também o primeiro a sair, assim como acontece no atendimento de um caixa de banco. Seus comandos básicos são o enqueue para adicionar um item no final da fila, o dequeue para remover o item que está no início e o front para consultar quem é o próximo da vez. Um exemplo prático muito comum é a fila de impressão de documentos, garantindo que os arquivos sejam impressos na exata ordem em que foram enviados.
O custo computacional, tanto a pilha quanto a fila realizam inserções e remoções em tempo constante, representado por O(1), desde que a fila seja implementada corretamente com ponteiros para o início e o fim (como o collections.deque no Python). Em contrapartida, a busca por um elemento específico no meio de qualquer uma das duas estruturas tem custo linear O(n), pois exige percorrer ou retirar os itens um a um até encontrar o valor desejado.

### Dissertativa 3

Por que se roda `apt update` antes de `apt upgrade`, e como o `apt` sabe que um pacote mudou sem abrir cada programa?

**Sua resposta:** O comando apt update é executado antes porque ele atualiza o catálogo local com as versões mais recentes disponíveis nos repositórios, enquanto o apt upgrade apenas lê esse catálogo para baixar e instalar as atualizações.
Quando você roda o apt update, o sistema consulta os servidores da internet configurados na máquina e baixa apenas os arquivos de índice (como o Packages.gz), que funcionam como um cardápio contendo os nomes e as versões de todos os programas disponíveis. Se você executar o apt upgrade sem fazer isso antes, o gerenciador vai olhar para uma lista desatualizada salva no seu computador e não saberá que existem versões novas para baixar.

### Dissertativa 4

Um arquivo `rw-r--r--` precisa virar um script que o **dono** e o **grupo** executam, e do qual os **outros** não podem nem ler. Dê o modo final em número e dois comandos `chmod` possíveis.

**Sua resposta:** O modo final em número é 750 (rwxr-x---), e os dois comandos chmod possíveis são chmod 750 arquivo e chmod ug+x,o-r arquivo. O arquivo inicial era:644.

### Dissertativa 5

Explique o caminho do fork ao Pull Request e diga por que não se dá `push` direto no repositório do professor.

**Sua resposta:** O fluxo do fork ao Pull Request permite que você copie um projeto para a sua própria conta, faça alterações locais e envie uma solicitação formal de revisão, enquanto o push direto é bloqueado por falta de permissão de escrita e para proteger a integridade do código original.
1: Fork (Bifurcação): Você acessa o repositório original no GitHub (ou plataforma similar) e clica em Fork. Isso cria uma cópia completa e independente daquele projeto dentro da sua própria conta remota, onde você possui controle total.
2: Clone: Você baixa essa sua cópia remota para a sua máquina local usando git clone, permitindo editar os arquivos no seu computador.
3: Branch e Commits: Boa prática é criar uma nova ramificação (branch) para trabalhar na sua tarefa. Você modifica os arquivos, salva as alterações na área de preparação (git add) e registra os pontos de histórico (git commit).
4: Push: Você envia os commits feitos no seu computador de volta para a sua cópia remota no GitHub (git push origin nome-da-branch). Até aqui, o repositório do professor continua intacto.
5: Pull Request (PR): Na interface do GitHub, você abre um Pull Request pedindo que o dono do repositório original puxe (pull) as alterações da sua branch para o projeto oficial. O professor recebe uma notificação, pode revisar o código linha por linha, deixar comentários, pedir ajustes e, por fim, aprovar a mesclagem (merge).
Não se dá push direto do repositório do professor pois:
Falta de permissão de escrita: Por padrão, apenas o criador do repositório e colaboradores explicitamente autorizados têm permissão para gravar alterações nele. Se você tentar dar git push no endereço original, o servidor recusará o acesso com um erro de permissão negada.
Segurança e controle de qualidade: Em ambientes acadêmicos ou projetos de código aberto, permitir que qualquer pessoa altere o código principal diretamente causaria conflitos constantes, sobrescrita de arquivos e quebra de funcionalidades. O Pull Request funciona como uma barreira de revisão obrigatória antes que qualquer código novo seja integrado.
Isolamento das entregas: No contexto de uma aula, cada aluno trabalha no seu próprio fork sem interferir no código dos colegas, mantendo o repositório do professor limpo como o modelo oficial da disciplina.
### Dissertativa 6

O trecho abaixo viola uma regra do Object Calisthenics. Diga qual e explique, em palavras, como corrigir (não é preciso reescrever o código).

```python
def liberar(existe, pago):
    if existe:
        if pago:
            return "liberado"
    return "negado"
```


**Sua resposta:** O código viola a regra número 1 do Object Calisthenics: apenas um nível de indentação por método.
Para corrigir esse problema, você deve aplicar a técnica de retorno antecipado (early return ou cláusulas de guarda). Em vez de aninhar uma condição dentro da outra até chegar ao resultado positivo, você verifica primeiro os casos de falha no início da função. Assim não fazendo vários níveis no código, deixando ele mais organizado e menos problemático no futuro

### Dissertativa 7

Explique a diferença entre stack e heap, onde ficam um primitivo e uma referência, e como a call stack se liga à estrutura de dados pilha.

**Sua resposta:** A stack (pilha) é uma região de memória rápida e ordenada destinada a dados temporários e ao controle de execução, enquanto o heap (monte) é um espaço maior e flexível reservado para objetos dinâmicos e complexos.
A diferença entre essas duas áreas está na organização e no tempo de vida dos dados. A stack possui tamanho fixo e funciona de maneira rígida e sequencial, onde o próprio sistema aloca e libera o espaço automaticamente, garantindo altíssima velocidade de acesso. Já o heap é uma área de memória livre e muito mais ampla, utilizada quando o programa precisa guardar dados cujo tamanho pode variar ou que precisam sobreviver por mais tempo, exigindo um gerenciamento específico (como o Garbage Collector ou liberação manual) para limpar o que não é mais usado.
os tipos primitivos como números inteiros, caracteres ou valores booleanos de tamanho fixo ficam armazenados diretamente dentro da stack, junto com a própria variável local. Por outro lado, objetos maiores e estruturados (como listas ou instâncias de classes) são alocados no heap, e a variável na stack guarda apenas a referência, ou seja, o endereço numérico que aponta para onde aquele objeto está guardado no heap.
Por fim, a call stack (pilha de chamadas) aplica na prática a regra LIFO (Last In, First Out) da estrutura de dados pilha para gerenciar as funções do programa. Cada vez que uma função é invocada, um bloco contendo suas variáveis locais e o ponto de retorno é empilhado no topo da call stack. Se essa função chamar outra, um novo bloco é colocado por cima, e assim por diante. Quando a função que está no topo termina sua tarefa, seu bloco é desempilhado e destruído imediatamente, devolvendo o controle da execução exatamente para a função que estava logo abaixo dela.
