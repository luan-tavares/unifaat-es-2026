# TF 15 · Revisão (simulado)

Nome: Gregório Gabriel de Campos
RA: 6326108
GitHub: https://github.com/Camposz1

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

**Sua resposta:** Os três pilares da orientação a objetos são o encapsulamento, a herança e o polimorfismo, e os três se apoiam na ideia de abstração, que consiste em expor apenas o essencial e esconder os detalhes internos. O encapsulamento reúne os dados e os métodos que lidam com eles dentro da mesma classe e controla o acesso a esses dados, mantendo os detalhes internos privados e oferecendo apenas os serviços públicos necessários; assim, as regras ficam concentradas em um único lugar e a implementação interna pode mudar sem afetar quem usa a classe. Um exemplo é uma classe `Conta` que guarda o saldo em um atributo privado (`__saldo`) e só permite movimentá-lo pelo método público `sacar()`, que verifica se há saldo suficiente antes de descontar o valor. A herança permite reaproveitar e especializar código quando existe uma relação de "é um" entre classes, fazendo com que a classe filha receba o que pertence à classe mãe e adicione o que é específico dela; por exemplo, `Arquivo` e `Pasta` herdando características comuns de uma classe mãe `Item`. Já o polimorfismo ocorre quando uma mesma chamada de método gera comportamentos distintos conforme o tipo real do objeto em tempo de execução, dispensando estruturas de `if` para testar qual classe está respondendo. No mesmo exemplo do sistema de arquivos, chamar `tamanho()` em um `Arquivo` devolve diretamente o seu tamanho em bytes, enquanto chamar o mesmo método em uma `Pasta` percorre seus filhos e soma o resultado de cada um.

### Dissertativa 2

Compare pilha e fila: regra, comandos, um exemplo de cada e o custo das operações.

**Sua resposta:** A pilha e a fila são estruturas de dados construídas com regras de entrada e saída opostas. A pilha segue a regra LIFO (o último elemento a entrar é o primeiro a sair), e todas as operações acontecem em uma única ponta, chamada de topo, por meio dos comandos de empilhar (`push`) e desempilhar (`pop`). Exemplos práticos de pilha são o recurso de desfazer (`Ctrl+Z`), o botão voltar do navegador e a pilha de chamadas de funções de um programa. Quanto ao custo, empilhar e desempilhar no topo são operações `O(1)`, mas chegar até um elemento no fundo exige percorrer ou retirar os itens de cima, custando `O(n)`. Já a fila segue a regra FIFO (o primeiro a entrar é o primeiro a sair), usando duas pontas distintas: enfileirar (`enqueue`) coloca o novo item no final e desenfileirar (`dequeue`) retira o item que está no começo. Um exemplo clássico é a fila de impressão ou o processamento de requisições em ordem de chegada. No custo das operações, quando a fila é implementada com `deque`, enfileirar e desenfileirar nas pontas custam `O(1)`; por outro lado, usar uma lista comum com `pop(0)` tornaria a remoção do início `O(n)`, porque o programa teria que deslocar todos os elementos restantes uma posição para a esquerda.

### Dissertativa 3

Por que se roda `apt update` antes de `apt upgrade`, e como o `apt` sabe que um pacote mudou sem abrir cada programa?

**Sua resposta:** Roda-se `apt update` antes de `apt upgrade` porque cada comando cumpre uma etapa diferente da atualização. O `apt update` não modifica nenhum programa instalado: ele apenas sincroniza o catálogo local com os repositórios, baixando os índices atualizados que informam quais pacotes e versões estão disponíveis. Em seguida, o `apt upgrade` consulta esse catálogo para descobrir quais pacotes já instalados possuem versões mais recentes e então baixar e instalar essas atualizações. Sem o `update` antes, o gerenciador consulta uma lista defasada, deixando de enxergar versões novas ou falhando ao buscar arquivos antigos que nem estão mais no servidor. Para detectar mudanças sem precisar abrir nem inspecionar o código de cada programa, o `apt` usa metadados de versão e hashes (uma espécie de impressão digital do arquivo, na qual qualquer alteração de um único byte produz um resultado completamente diferente). Os índices baixados no `update` vêm assinados e trazem a versão e o hash de cada pacote; assim, o `apt` compara o que está listado no índice com o que está registrado como instalado, baixa somente os pacotes que realmente mudaram e, antes de instalar, recalcula e confere o hash de cada arquivo baixado. Se o hash não coincidir, significa que o arquivo foi corrompido ou adulterado, e o `apt` bloqueia a instalação.

### Dissertativa 4

Um arquivo `rw-r--r--` precisa virar um script que o **dono** e o **grupo** executam, e do qual os **outros** não podem nem ler. Dê o modo final em número e dois comandos `chmod` possíveis.

**Sua resposta:** Partindo da permissão inicial `rw-r--r--`, cada letra tem um peso numérico (`r = 4`, `w = 2`, `x = 1` e `- = 0`) na ordem dono, grupo e outros, o que corresponde ao modo inicial `644` (dono `rw-` = 4 + 2 = 6; grupo `r--` = 4; outros `r--` = 4). Aplicando o que foi pedido, o dono mantém leitura e escrita e ganha execução, passando de `rw-` para `rwx`, cuja soma é 4 + 2 + 1 = 7 (ou 6 + 1 = 7); o grupo mantém a leitura e ganha execução, passando de `r--` para `r-x`, cuja soma é 4 + 1 = 5; e os outros perdem a permissão de leitura, passando de `r--` para `---`, que vale 0 (4 - 4 = 0). Juntando os três dígitos na ordem dono, grupo e outros, o modo final em número é `750` (`rwxr-x---`). Dois comandos `chmod` possíveis para aplicar essa mudança são a forma numérica `chmod 750 arquivo` e a forma simbólica `chmod u+x,g+x,o-r arquivo` (ou ainda `chmod ug+x,o-r arquivo`).

### Dissertativa 5

Explique o caminho do fork ao Pull Request e diga por que não se dá `push` direto no repositório do professor.

**Sua resposta:** Não se dá `push` direto no repositório do professor porque o repositório pertence à conta dele e apenas o dono ou colaboradores convidados têm permissão de escrita; por ser público, qualquer aluno pode ler e clonar, mas uma tentativa de `git push` direto é recusada pelo GitHub com erro `403`, protegendo o `main` oficial contra alterações indevidas. Para contornar isso e entregar o trabalho de forma segura, o fluxo começa com um fork feito no próprio GitHub (não é um comando do Git), que cria uma cópia do repositório dentro da conta do aluno, onde ele pode escrever livremente. Depois, o aluno clona o seu fork para o computador — que fica configurado como o remote `origin` (usado para `push`) — e cadastra o repositório do professor como remote `upstream` (usado apenas para leitura). Antes de iniciar um trabalho, atualiza-se a branch `main` local com `git pull --ff-only upstream main`, mantendo-a como espelho fiel do professor, e cria-se uma branch própria a partir dela (como `git switch -c RA-tf-NN`) para desenvolver e commitar o TF. Em seguida, essa branch é enviada para o fork do aluno com `git push -u origin RA-tf-NN`. Por fim, no site do GitHub, abre-se o Pull Request (que também é um recurso do GitHub, e não um comando do Git), apontando a branch do fork como origem (`head`) e o `main` do professor como destino (`base`). O PR é o pedido para o professor revisar e puxar aquele trabalho; ele não modifica o repositório sozinho e, na disciplina, serve como a entrega oficial do TF (sem ser mesclado), sendo atualizado automaticamente caso novos commits sejam enviados na mesma branch.

### Dissertativa 6

O trecho abaixo viola uma regra do Object Calisthenics. Diga qual e explique, em palavras, como corrigir (não é preciso reescrever o código).

```python
def liberar(existe, pago):
    if existe:
        if pago:
            return "liberado"
    return "negado"
```


**Sua resposta:** Esse trecho viola a primeira regra do Object Calisthenics, que limita cada método ou função a apenas um nível de indentação, já que há um `if` dentro de outro `if` (o padrão conhecido como código *hadouken*). Para corrigir, aplica-se a técnica de *fail first* com cláusulas de guarda, ou seja, testar primeiro o que impede a liberação e sair cedo da função. Em vez de aninhar as verificações positivas, faz-se primeiro um teste para o caso de não existir, retornando `"negado"` imediatamente; logo abaixo, no mesmo nível de indentação, faz-se outro teste para o caso de não estar pago, também retornando `"negado"`. Passando pelas duas checagens, o fluxo chega ao final da função no nível principal e retorna `"liberado"`. Assim, elimina-se o aninhamento mantendo apenas um nível de indentação e sem precisar introduzir nenhum `else`, o que também respeita a segunda regra.

### Dissertativa 7

Explique a diferença entre stack e heap, onde ficam um primitivo e uma referência, e como a call stack se liga à estrutura de dados pilha.

**Sua resposta:** A stack e o heap são duas regiões distintas da memória de um programa em execução. A stack é rápida, gerenciada automaticamente e tem tamanho limitado; ela guarda os frames das chamadas de função, contendo parâmetros e variáveis locais que existem apenas enquanto a função está rodando e são descartados assim que ela retorna. O heap, por sua vez, é uma área muito maior e sem ordem fixa destinada a armazenar objetos de tamanho variável e ciclo de vida mais longo, acessados por endereço de memória e liberados pelo gerenciador de memória (como o coletor de lixo) somente quando nenhuma referência aponta mais para eles. No modelo clássico de memória, um tipo primitivo armazena o próprio valor diretamente na variável dentro da stack, enquanto uma referência é uma variável na stack que guarda apenas o endereço do objeto real localizado no heap; por isso, ao atribuir `b = a` em uma lista ou instância, copia-se apenas o endereço e as duas variáveis passam a apontar para o mesmo objeto no heap (no Python, todos os objetos vivem no heap e os frames guardam os nomes que os referenciam, com tipos imutáveis como `int`, `float`, `bool` e `str` se comportando como primitivos). Já a call stack liga-se diretamente à estrutura de dados pilha porque aplica a regra LIFO às chamadas de função: cada chamada empilha um novo frame no topo, que representa a função em execução no momento, e cada retorno desempilha esse frame, fazendo com que a última função chamada seja sempre a primeira a terminar. Como a stack tem limite fixo, uma recursão sem condição de parada empilha frames sem parar até provocar o estouro da pilha (`RecursionError`, o *stack overflow*).
