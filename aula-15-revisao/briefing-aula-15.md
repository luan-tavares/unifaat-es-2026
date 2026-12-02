Briefing para produção audiovisual e de conteúdo
Aula Completa
2026.2



Professor: Luan Tavares Lourenço
Disciplina: Engenharia de Software


Aula:
1☐ 2☐ 3☐ 4☐ 5☐ 6☐ 7☐ 8☐ 9☐ 10☐ 11☐ 12☐ 13☐ 14☐ 15☒ 16☐


Título da aula:

Revisão


Opção do TA:  Vídeo ☐Texto ☒

1 - Introdução

Esta aula não traz conteúdo novo. Ela amarra as **Aulas 07 a 14** para a **prova do 2º bimestre** e diz onde colocar a energia de estudo. A prova cobra **entender o porquê**, e o cálculo aparece em um lugar só: o **chmod**. Por isso o peso desta revisão é este:

| Bloco | Aulas | Peso na revisão |
| --- | --- | --- |
| **Orientação a objetos e os pilares** | 08 e 09 | **Alto**: é o coração do bimestre |
| **Estruturas de dados** | 10 | **Alto** |
| **Object Calisthenics** | 11 | **Médio**: saber reconhecer cada regra no código |
| **Gerenciador de dependências** | 07 e 14 | **Alto**: apt, pip, venv, requirements |
| **chmod e chown, com o cálculo** | 14 | **Alto**: cai com conta |
| **Git: clone, pull, fork e Pull Request** | 05 e 12 | **Alto**: o conceito, não só o comando |

O caminho é o da ordem do semestre: objetos, pilares, estruturas, calistenia, dependências, permissões e Git. No fim há um **treino de cálculo do chmod**, **sete dissertativas com resposta-modelo**, um **checklist** e **20 questões** no formato da prova, com gabarito. **Resolva sem olhar** e só depois confira.

2 - Mapa das aulas 7 a 14

| Aula | Tema | A ideia que fica |
| --- | --- | --- |
| **07** | Python | Linguagem é ferramenta; `venv` e `requirements.txt` isolam dependências |
| **08** | Objetos | Classe é o molde, objeto é o dado criado dele; `self` e construtor |
| **09** | Pilares | Encapsulamento, herança e polimorfismo; interface é a abstração nua |
| **10** | Estruturas de dados | Tipo, estrutura, referência; lista, tupla, dict, pilha, fila, árvore, grafo |
| **11** | Object Calisthenics | Sete restrições que empurram para código modular |
| **12** | Branches, fork e PR | Fork na sua conta, branch própria, PR como entrega |
| **13** | Arquitetura | Custo de reversão, PO x Tech Lead (conceitual) |
| **14** | Linux básico | Kernel, distro, gerenciador de pacotes, `rwx`, `chmod`, `chown` |

3 - Orientação a objetos (Aulas 08 e 09)

3.1 - Classe, objeto e instância

Um **objeto** é a representação, dentro do programa, de uma coisa do problema: tem **dados** e **sabe fazer coisas** com eles, os dois no mesmo lugar. A **classe** é o **molde**: descreve como o objeto vai ser. O objeto é o dado criado a partir do molde, e por isso também se chama **instância**. Do mesmo molde saem quantos objetos se queira, cada um com os **seus** dados.

| | O que é | Exemplo |
| --- | --- | --- |
| **Classe** | O molde: define propriedades e métodos | `Aluno` |
| **Objeto (instância)** | O dado criado do molde | `ana`, `bruno` |
| **Propriedade (atributo)** | O que o objeto **tem** | `nome`, `notas` |
| **Método** | O que o objeto **faz** | `calcular_media()` |

A ligação com o primeiro bimestre: a classe é a `struct` do C com um acréscimo, as **funções** que trabalham com os dados.

3.2 - `self` e construtor

O **`self`** é o primeiro parâmetro de todo método e aponta para **o objeto que chamou**. Em `ana.adicionar_nota(8)`, o Python entrega `ana` ao `self`, e é por isso que `self.notas` é a lista da Ana e não a do Bruno. Os métodos são escritos **uma vez** e servem para todos os objetos.

O **construtor** é o método chamado **na hora em que o objeto nasce**. Em Python se chama `__init__`. Ele garante que **todo objeto já nasça completo**.

```python
class Aluno:
    def __init__(self, nome, ra):
        self.nome = nome
        self.ra = ra
        self.notas = []          # dentro do construtor: cada objeto ganha a SUA lista

    def adicionar_nota(self, nota):
        self.notas.append(nota)

    def calcular_media(self):
        return sum(self.notas) / len(self.notas)


ana = Aluno("Ana", 1234)
bruno = Aluno("Bruno", 5678)
ana.adicionar_nota(8)
ana.adicionar_nota(9)
bruno.adicionar_nota(4)

print(ana.calcular_media())      # 8.5
print(bruno.calcular_media())    # 4.0
print(ana is bruno)              # False: dois objetos
```

**Pegadinha clássica:** `self.notas = []` **dentro** do `__init__` dá uma lista para cada objeto. Se a lista fosse criada fora do construtor, na classe, ela seria **compartilhada** por todos.

3.3 - Relacionamento entre objetos

Um objeto pode guardar **outro objeto** numa propriedade, o que se chama **injetar**. Ele guarda uma **referência**, não uma cópia. Dois relacionamentos caem sempre:

- **"É um"** é a **herança**: `Arquivo` *é um* `Item`.
- **"Tem um"** é a **composição ou associação**: `Turma` *tem um* `Professor`; a pasta *tem* filhos.

Quanto aos números: **um para um** (turma e professor) ou **um para muitos** (turma e alunos, guardados numa lista). Regra de bolso para a prova: **"é um" → herança; "tem um" → composição**. Usar herança onde só existe "tem um" é erro de projeto.

3.4 - Os três pilares e a abstração

**Abstrair** é **recortar o essencial e ignorar o detalhe**. O que sobra é a **interface** (o que eu uso); o que foi ignorado é a **implementação** (como funciona por dentro). Cada pilar é a mesma operação aplicada em um lugar diferente:

| Pilar | Em uma frase | Abstração embutida | Exemplo da aula |
| --- | --- | --- | --- |
| **Encapsulamento** | Agrupar dados e métodos e **controlar o acesso** | Separa **interface** de **implementação** | `mover_para()` por fora, `__filhos` por dentro |
| **Herança** | Reaproveitar e especializar (relação **"é um"**) | Separa o **geral** do **específico** | `Item` é a mãe; `Pasta` e `Arquivo` são filhas |
| **Polimorfismo** | A **mesma chamada** com comportamentos diferentes | Separa **o que se pede** de **como é feito** | `tamanho()` do arquivo x da pasta |

3.5 - Encapsulamento: modificadores de acesso

| Nível | Quem acessa | Java | Python |
| --- | --- | --- | --- |
| **Público** | Qualquer um | `public` | `self.nome` |
| **Protegido** | A classe e as **filhas** | `protected` | `self._nome` (**só convenção**) |
| **Privado** | Só a própria classe | `private` | `self.__nome` (**renomeação**) |

Em Java **o compilador proíbe**; em Python **a convenção pede**. O privado do Python usa o ***name mangling***: `self.__filhos` vira `_Classe__filhos` por baixo dos panos. Não é um cofre: quem souber a regra ainda chega lá. A frase da aula: o Python é **orientado a objetos no modelo e permissivo na disciplina**. Para apertar a cerca existem o sublinhado duplo, a `property` e o `__slots__` (que **impede criar atributos novos**). Um cuidado: devolver a própria lista por um getter **vaza** a lista, porque quem recebe pode alterá-la.

```python
class Conta:
    __slots__ = ("__saldo",)             # nenhum atributo novo é aceito

    def __init__(self, saldo):
        self.__saldo = saldo             # privado

    @property
    def saldo(self):                     # de fora, só leitura
        return self.__saldo

    def sacar(self, valor):              # o serviço, com a regra dentro
        if valor > self.__saldo:
            raise ValueError("saldo insuficiente")
        self.__saldo -= valor


conta = Conta(100)
conta.sacar(30)
print(conta.saldo)       # 70
conta.saldo = 999        # AttributeError: a cerca está fechada
```

O ganho do encapsulamento: **a classe pode mudar por dentro sem quebrar quem a usa**.

3.6 - Herança e polimorfismo

Na **herança**, a filha recebe tudo o que a mãe tem e acrescenta o que é só dela; `super().__init__()` reaproveita o construtor da mãe. O aviso da aula: herança cria **acoplamento forte**, porque mudar a mãe muda todas as filhas.

No **polimorfismo**, a filha **sobrescreve** (*override*) o método da mãe e o Python escolhe qual executar **em tempo de execução**, olhando o objeto real. O sinal de que há polimorfismo é a **ausência de `if` perguntando o tipo**.

```python
class Item:
    def __init__(self, nome):
        self.nome = nome


class Arquivo(Item):
    def __init__(self, nome, tamanho_bytes):
        super().__init__(nome)
        self.bytes = tamanho_bytes

    def tamanho(self):
        return self.bytes


class Pasta(Item):
    def __init__(self, nome):
        super().__init__(nome)
        self.filhos = []

    def tamanho(self):
        total = 0
        for filho in self.filhos:
            total = total + filho.tamanho()    # cada filho responde do seu jeito
        return total


docs = Pasta("docs")
docs.filhos.append(Arquivo("a.txt", 100))
docs.filhos.append(Arquivo("b.txt", 20))
print(docs.tamanho())    # 120
```

Dois pontos de prova. **O Python não tem sobrecarga** (*overload*): se duas funções têm o mesmo nome, a última substitui a primeira (para variar os argumentos, usa-se valor padrão). Já o **duck typing** ("se anda como pato e grasna como pato, é um pato") faz polimorfismo **sem herança**: qualquer objeto com o método serve.

3.7 - Interface

**Interface** é um **contrato**: diz **o que** precisa ser oferecido e não diz **como**. No conceito clássico, é só uma lista de métodos, **sem estado e sem implementação**. A analogia é a tomada: ela não sabe o que será ligado, e o aparelho não sabe de onde vem a energia, porque os dois seguem o mesmo formato de plugue. Em Python se escreve com a biblioteca `abc` (`ABC` e `@abstractmethod`) e a classe abstrata **não pode ser instanciada** (`TypeError`). Em Java, com a palavra `interface` e `implements`. Nos três pilares a abstração aparece **misturada** com outra coisa; **na interface ela aparece nua**, e por isso há quem a conte como quarto pilar.

```python
from abc import ABC, abstractmethod


class Medivel(ABC):
    @abstractmethod
    def tamanho(self):
        pass


Medivel()     # TypeError: não instancia classe abstrata
```

4 - Estruturas de dados (Aula 10)

4.1 - Dado, tipo e estrutura

**Dado** é valor bruto, e tudo em computação é binário. O **tipo** diz **como ler** aqueles bits. A **estrutura de dados** é a regra de **como os valores se organizam na memória e como se encontram depois**. Toda estrutura faz **leitura** (consultar) e **escrita** (incluir, alterar, remover), e o que importa é o **custo** de cada uma em passos: **O(1)** é "1 passo, não importa o tamanho" e **O(n)** é "os passos crescem com a quantidade de dados". O ponto central: **leitura e escrita são antagônicas**; ganhar numa costuma custar na outra.

4.2 - Primitivo x referência

| | **Primitivo** | **Referência** |
| --- | --- | --- |
| **A variável guarda** | O valor em si | O **endereço** do objeto |
| **Copiar (`b = a`)** | Copia o valor: independentes | Copia o endereço: **dois nomes, um objeto** |
| **Exemplos** | `int`, `float`, `bool`, `str` | `list`, `dict`, `tuple`, objetos de classe |

```python
x = [1, 2]
y = x                # copia o endereço
y.append(3)
print(x)             # [1, 2, 3]: x mudou junto
print(x is y)        # True: é o mesmo objeto

z = x.copy()         # objeto novo de verdade
z.append(4)
print(x, z)          # [1, 2, 3] [1, 2, 3, 4]
```

O `is` pergunta "é o **mesmo objeto**?", e o `==` pergunta "tem o **mesmo valor**?". Uma estrutura **nativa** já vem na linguagem, sem `import`: o Python traz `list`, `tuple` e `dict`.

4.3 - Stack e heap: onde vivem primitivos e referências

A memória de um programa em execução tem duas regiões que importam aqui. A **stack** (pilha) guarda as **chamadas de função**: cada chamada ganha um **frame**, com os seus parâmetros e variáveis locais, e o frame **some quando a função termina**. É rápida, automática e de **tamanho limitado**. O **heap** é a região grande onde ficam os **objetos**, de tamanho variável e vida mais longa: é acessado **por endereço** e liberado pelo gerenciador de memória (no Python, a contagem de referências e o coletor de lixo).

| | **Stack** | **Heap** |
| --- | --- | --- |
| **O que guarda** | Frames: parâmetros e variáveis locais | Os **objetos** (listas, dicionários, instâncias) |
| **Organização** | **Pilha** (LIFO) | Sem ordem; acesso por **endereço** |
| **Vida** | Termina **com a função** | Enquanto **alguém ainda referenciar** |
| **Gestão** | Automática, ao chamar e retornar | Gerenciador de memória (coletor de lixo) |
| **Limite** | Pequeno: **estoura** (`RecursionError`) | Grande: só acaba a memória |

Isso explica o **primitivo x referência** da seção anterior. Num modelo de C ou Java, o **primitivo** guarda o **valor dentro da própria variável**, que mora na stack; a **referência** é uma variável na stack que guarda o **endereço**, e o **objeto** em si mora no heap. Por isso `b = a` com referência copia só o endereço: os dois nomes apontam para o **mesmo objeto no heap**. Uma observação de honestidade sobre o Python: **tudo é objeto e todo objeto vive no heap**; o que mora no frame são os **nomes**, que guardam referências. Os tipos `int`, `float`, `bool` e `str` apenas **se comportam** como primitivos, por serem imutáveis.

```python
def criar():
    idade = 19              # nome no frame (stack)
    notas = [7, 9]          # nome no frame; a lista fica no heap
    return notas


turma = criar()             # o frame de criar() some, mas a lista continua no heap
print(turma)                # [7, 9]: ainda há uma referência a ela
```

O frame de `criar()` saiu da stack quando a função retornou, mas a lista **sobreviveu** porque `turma` ainda a referencia. Quando **ninguém** mais aponta para um objeto, o coletor de lixo o libera.

4.4 - Lista, tupla e dicionário

| Estrutura | Característica | Ler | Escrever | Preço |
| --- | --- | --- | --- | --- |
| **Lista** (array, vetor) | Ordenada, por posição, **mutável** | Por posição: **O(1)** | `append` no fim: **O(1)**; `insert(0, x)`: **O(n)** | Achar por valor (`x in lista`) é **O(n)** |
| **Tupla** | Como a lista, mas **imutável** | Por posição: **O(1)** | Não existe: "alterar" é criar outra, **O(n)** | Não muda; ganha **segurança** e pode ser **chave de dicionário** |
| **Dicionário** (HashMap) | Pares **chave → valor**, chave única e imutável | Por chave: **O(1)** | Por chave: **O(1)** | **Memória** (slots vazios) e achar por **valor** é **O(n)** |

O dicionário é rápido porque usa uma **tabela de espalhamento**: a chave passa por uma função de ***hash*** que diz **onde** o valor está, sem percorrer. Por isso a chave precisa ser **imutável** (o *hash* não pode mudar). Para escolher: sequência que cresce e muda → **lista**; valores fixos que andam juntos → **tupla**; achar pelo nome ou código → **dicionário**.

4.5 - Pilha, fila e árvore (não nativas)

O Python não traz pilha, fila nem árvore prontas: elas são **classes que usam uma estrutura nativa por dentro** (privada, o encapsulamento a serviço dos dados) e expõem só os comandos que definem a estrutura.

| Estrutura | Regra | Comandos | Exemplos | Custo |
| --- | --- | --- | --- | --- |
| **Pilha** (stack) | **LIFO**: último a entrar, primeiro a sair | empilhar (`push`), desempilhar (`pop`) | Ctrl+Z, botão voltar, **pilha de chamadas** | Topo **O(1)**; ler o fundo **O(n)** |
| **Fila** (queue) | **FIFO**: primeiro a entrar, primeiro a sair | enfileirar (`enqueue`), desenfileirar (`dequeue`) | Impressão, requisições, mensageria | Pontas **O(1)** com `deque`; `lista.pop(0)` é **O(n)** |
| **Árvore** | **Hierarquia**: um pai por nó, vários filhos | adicionar, percorrer (recursão) | Arquivos, HTML, organograma | Mover/adicionar **O(1)**; buscar sem caminho **O(n)** |

Vocabulário da árvore: **nó**, **raiz** (o primeiro), **filhos**, **folha** (nó sem filhos). A pilha de chamadas explica a **recursão**: a última função que entrou é a primeira que termina, e uma recursão sem condição de parada estoura a pilha (`RecursionError`, o *stack overflow*).

```python
pilha = []
pilha.append(1)
pilha.append(2)
pilha.append(3)
print(pilha.pop())    # 3: o último a entrar
print(pilha.pop())    # 2
pilha.append(4)
print(pilha)          # [1, 4]
```

4.6 - A call stack é a estrutura de dados pilha

A palavra **stack** aparece em dois sentidos que se encaixam. Um é a **estrutura de dados pilha** (a regra LIFO, com empilhar e desempilhar, que montamos com uma classe e uma lista). O outro é a **região de memória** do programa onde ficam as chamadas. A **call stack** (pilha de chamadas) é a **estrutura de dados pilha aplicada às chamadas de função**: chamar uma função é **empilhar** um frame, e ela terminar é **desempilhar** esse frame. Só o **topo** é acessível, e o topo é a função que está executando. Como a regra é LIFO, **a última função chamada é a primeira a terminar**.

| Estrutura de dados pilha | Call stack |
| --- | --- |
| **Empilhar** (`push`) | **Chamar** a função: nasce um frame |
| **Desempilhar** (`pop`) | A função **retorna**: o frame some |
| **Topo** | A função **em execução** |
| **Pilha vazia** | O programa terminou |
| **Estourar** a pilha | `RecursionError` (*stack overflow*) |

```python
def soma(n):
    if n == 0:
        return 0
    return n + soma(n - 1)


print(soma(3))    # 6
# Pilha de chamadas (a base é a esquerda, o topo é a direita):
# soma(3) -> soma(3), soma(2) -> soma(3), soma(2), soma(1) -> ..., soma(0)
# soma(0) devolve 0 e sai; depois soma(1) devolve 1; soma(2) devolve 3; soma(3) devolve 6.
# Entraram 3, 2, 1, 0 e saíram 0, 1, 2, 3: o inverso, como numa pilha.
```

A **recursão sem condição de parada** empilha frames sem parar até a stack, que tem tamanho limitado, estourar (no Python o limite padrão é de 1000 chamadas, e o erro é `RecursionError`). O ***stack trace*** que o Python mostra quando algo quebra é a **lista dos frames** da pilha naquele momento.

**Pegadinha de nome:** o **heap** da memória (a região dos objetos) **não é** a estrutura de dados *heap* (uma árvore de prioridade); só o nome coincide. Já a **stack** da memória **é**, de fato, uma pilha.

4.7 - Grafo, e o Git como grafo

O **grafo** é um conjunto de **nós** (vértices) e **arestas** (ligações). Qualquer nó pode ligar a qualquer outro e pode haver **ciclo**. **A árvore é um grafo com regras a mais**: sem ciclos e com um único pai por nó. Exemplos: rede social, mapa, internet e o **Git**. No histórico do Git, cada **commit é um nó**, a aresta é o **ponteiro para o commit pai**, a **branch** é só um **ponteiro para um commit**, e o **merge** é um commit com **dois pais**. As setas só apontam para trás, sem ciclo: é um **DAG** (grafo dirigido acíclico), que o `git log --graph` desenha.

5 - Object Calisthenics (Aula 11)

5.1 - A ideia

**Calistenia** é o treino com o peso do próprio corpo. O **Object Calisthenics**, de Jeff Bay, é o mesmo para código: **restrições artificiais** que forçam a escrever em objetos pequenos. É um **exercício**, não uma meta para todo código, e a ideia que unifica as sete regras é a **modularização**: cada unidade com **uma responsabilidade**. A aula aprofunda **sete pontos**:

| # | Ponto | Em uma frase | Grupo |
| --- | --- | --- | --- |
| 1 | **Um nível de indentação** por método | Se aninhou, **extraia** para um método com nome | Fluxo |
| 2 | **Não usar `else`** | Saia cedo (*early return*) ou comece com o valor padrão | Fluxo |
| 3 | **Obsessão por tipos primitivos** (*wrap all primitives*) | Nota é uma `Nota`, não um `float` | Dados |
| 4 | **Coleção de primeira classe** | Quem tem uma lista **não tem mais nada** | Dados |
| 5 | **Um ponto por linha** (**Lei de Demeter**) | Fale só com os amigos, **não fale com estranhos** | Acesso |
| 6 | **Sem getters/setters** (*Tell, Don't Ask*) | **Diga** ao objeto o que fazer, não **pergunte** | Acesso |
| 7 | **Entidades pequenas** | Classe pequena, **no máximo duas variáveis de instância** | Tamanho |

5.2 - Como reconhecer cada regra no código

**Pontos 1 e 2: fluxo.** O sintoma do ponto 1 é o **código hadouken** (*arrow code*): `if` dentro de `if` dentro de `if`, formando uma seta para a direita. A cura é o **fail first**: testar logo o que está errado e **sair cedo** (cláusula de guarda). Há **três saídas para o `else`**: retorno antecipado, **valor padrão antes do `if`** e **polimorfismo**.

```python
def certificado(existe, matriculado, frequencia, nota):
    if not existe:
        return "negado: aluno não existe"
    if not matriculado:
        return "negado: sem matrícula"
    if frequencia < 75:
        return "negado: frequência abaixo de 75%"
    if nota < 6:
        return "negado: nota abaixo de 6"
    return "certificado emitido"


def situacao(media):
    resultado = "reprovado"      # valor padrão antes do if
    if media >= 6:
        resultado = "aprovado"
    return resultado
```

**Pontos 3 e 4: dados.** *Primitive Obsession* é usar `int`, `float` e `str` soltos para conceitos do domínio (RA, nota, e-mail). O RA e a nota são ambos números e o sistema **não sabe a diferença**. A cura é uma classe pequena que **carrega a regra** e a valida na criação (a `Nota` entre 0 e 10). A coleção de primeira classe é a `Turma` que guarda a lista e devolve **outra `Turma`**, não a lista crua.

**Pontos 5 e 6: acesso.** `tf.pai.pai.pai.nome` viola a **Lei de Demeter**: cada ponto a mais é uma dependência da estrutura interna de outro objeto. A cura é pedir ao vizinho direto (`arquivo.disco()`). Exceção aceita: encadear métodos que **devolvem o mesmo tipo** (`texto.strip().lower()`). O `if conta.get_saldo() >= 30: conta.set_saldo(...)` viola o *Tell, Don't Ask*; a cura é `conta.sacar(30)`, com a regra **dentro** da conta.

**Ponto 7: tamanho.** A regra original fala de classes de até cerca de **50 linhas** e **no máximo duas variáveis de instância**. O resultado são **muitas classes pequenas**, cada uma com **um assunto só**. As duas regras que ficaram de fora: **não abreviar nomes** e limitar o tamanho de pacote.

5.3 - Quando não seguir

O custo é real: **mais arquivos, mais classes e mais indireção**. Relaxa-se em **scripts curtos e descartáveis**, em **dados puros** (uma `dataclass` só com campos), em **idiomas da linguagem** e quando o **desempenho for medido**. O treino serve para relaxar **por escolha, e não por ignorância**.

6 - Gerenciador de dependências (Aulas 07 e 14)

6.1 - Dependência e árvore de dependências

**Dependência** é o código escrito por outras pessoas de que o seu projeto precisa para funcionar. Quase nenhum programa vive sozinho: o `git` precisa de uma biblioteca de HTTPS, outra de compactação, o Perl e assim por diante, e cada uma pode precisar de outras. Esse encadeamento é a **árvore de dependências**. Instalar tudo na mão exigiria descobrir versões que combinam e a ordem certa, e uma versão incompatível quebra o programa sem explicação.

O **gerenciador de pacotes** resolve isso: **você pede um programa só, e ele baixa o programa e toda a sua árvore de dependências**, na versão certa, de um repositório confiável, e **guarda o registro** do que instalou para poder **atualizar** ou **remover** depois, sem sujeira.

6.2 - O `apt` e a rotina `update` x `upgrade`

```bash
# sudo: executa UM comando como administrador (instalar mexe em /usr/bin).
# update: atualiza a LISTA (o catálogo) de pacotes. Não instala nada.
sudo apt update

# upgrade: instala as versões novas dos pacotes JÁ instalados, usando o catálogo.
sudo apt upgrade -y

# install: instala o pacote E toda a árvore de dependências que faltar.
sudo apt install unzip -y

# show / apt-cache depends: mostram as dependências de um pacote.
apt show git
apt-cache depends git

# remove: desinstala; autoremove: tira as dependências que ninguém mais usa.
sudo apt remove unzip
sudo apt autoremove
```

| Comando | O que faz | Muda algum programa? |
| --- | --- | --- |
| `sudo apt update` | Baixa a **lista** atualizada de pacotes e versões | **Não**: só o catálogo |
| `sudo apt upgrade` | **Instala as versões novas** dos pacotes que já estão na máquina | **Sim** |

A **ordem importa**: primeiro `update`, depois `upgrade`. Sem o `update`, o `apt` enxerga o catálogo antigo e pode falhar com *Unable to locate package* ou erro 404. A rotina de máquina nova é `sudo apt update && sudo apt upgrade -y` (o `&&` só roda o segundo se o primeiro der certo).

O segredo para atualizar sem abrir cada programa são os ***hashes*** (a "impressão digital" de um arquivo: **se um byte mudar, o hash muda**). O `update` baixa os **índices**, que listam cada pacote com **versão e hash** e vêm **assinados**; o `upgrade` baixa **apenas** os pacotes com versão nova e **confere o hash** de cada arquivo: se não bater, o arquivo está corrompido ou adulterado e o `apt` **recusa**.

6.3 - Famílias de gerenciadores

| Gerenciador | Família | Formato | Instalar o git |
| --- | --- | --- | --- |
| **apt** (por baixo, `dpkg`) | Debian, Ubuntu, Mint | `.deb` | `sudo apt install git` |
| **dnf** (antes `yum`; por baixo, `rpm`) | Red Hat, Fedora | `.rpm` | `sudo dnf install git` |
| **pacman** | Arch, Manjaro | `.pkg.tar.zst` | `sudo pacman -S git` |
| **zypper** | SUSE, openSUSE | `.rpm` | `sudo zypper install git` |
| **apk** | Alpine | `.apk` | `apk add git` |

Fora do Linux: **Homebrew** (`brew`) no macOS; **winget** (já vem no Windows) e **Chocolatey** (`choco`, que **não vem instalado**) no Windows. Quem programa tende a **escolher a distro pelo gerenciador**, porque é a ferramenta usada todo dia; o ecossistema do `apt` tem a maior documentação, e por isso o curso usa **Ubuntu**.

6.4 - Gerenciador do sistema x gerenciador da linguagem

O gerenciador **do sistema** (`apt`, `dnf`) cuida dos **programas**. O gerenciador **da linguagem** cuida das **bibliotecas do seu projeto**: `pip` (Python, bibliotecas no **PyPI**), `npm` (JavaScript) e `composer` (PHP). A lógica é a mesma: você **declara o que precisa** e ele resolve a árvore inteira.

6.5 - Ambiente virtual, `requirements.txt` e Git

O problema: o projeto A precisa da versão 1 de uma biblioteca e o B precisa da versão 2; instaladas no mesmo lugar, **uma sobrescreve a outra** ("na minha máquina funciona"). O Ubuntu recente **recusa** o `pip install` direto no Python do sistema com o erro **`externally-managed-environment`**, porque o próprio sistema usa esse Python.

O **`venv`** é uma **pasta dentro do projeto** que funciona como um Python particular, com interpretador e bibliotecas próprios. É o princípio de isolamento da virtualização (Aula 02), em escala mínima: sem máquina virtual, só uma pasta. Ativar o venv coloca a pasta de binários do ambiente **na frente do `PATH`**, e por isso o `python` passa a ser o do projeto.

```bash
# Cria o ambiente numa pasta oculta chamada .venv.
python3 -m venv .venv

# Ativa: o prompt passa a mostrar (.venv) e o PATH aponta para .venv/bin.
source .venv/bin/activate

# Instala a biblioteca SÓ dentro deste ambiente.
pip install requests

# Gera a lista com as versões exatas (a RECEITA).
pip freeze > requirements.txt

# Em outra máquina, com um venv novo ativo, recria o mesmo ambiente.
pip install -r requirements.txt

# Sai do ambiente.
deactivate
```

O `requirements.txt` é a **receita** e a pasta `.venv` é o **prato pronto**: **versiona-se a receita, não o prato**. A `.venv` vai para o `.gitignore` (é pesada e só funciona na máquina onde nasceu); o `requirements.txt` **vai para o repositório**. No Windows a pasta de binários se chama `Scripts` (no Linux é `bin`).

6.6 - Erros que a prova gosta de cobrar

| Mensagem ou sintoma | Causa | Solução |
| --- | --- | --- |
| `Permission denied` ao rodar `apt install` | Faltou o `sudo` | `sudo apt install ...` |
| `Unable to locate package` ou erro 404 | Catálogo desatualizado | `sudo apt update` antes |
| `externally-managed-environment` | `pip` direto no Python do sistema | Criar e ativar um `venv` |
| `ModuleNotFoundError` após clonar o projeto | Dependências não instaladas | venv novo + `pip install -r requirements.txt` |
| Subiu a `.venv` para o GitHub | Faltou o `.gitignore` | Colocar `.venv` no `.gitignore` |

7 - Linux: permissões, chmod e chown (Aula 14)

7.1 - Quem é quem

Cada arquivo e cada processo tem um **dono**, e o kernel confere isso **a cada pedido**. **Usuário** é uma conta (nome, **UID** e pasta em `/home`). **Grupo** é um conjunto de usuários para dar a mesma permissão a vários de uma vez. **root** é o administrador, de **UID 0**, que pode **tudo**; por isso não se trabalha como root, usa-se o **`sudo`** para elevar **um único comando**. Comandos de consulta: `whoami`, `id`, `groups`. As contas ficam em `/etc/passwd` e os grupos em `/etc/group`.

7.2 - Lendo o `ls -la`

```text
-rwxr-xr--  1  luan  dev   1234  Nov 25 10:00  deploy.sh
drwxr-xr-x  3  luan  luan  4096  Nov 25 09:30  projetos
│└┬┘└┬┘└┬┘     │     │
│ │  │  │      │     └── grupo dono
│ │  │  │      └──────── usuário dono
│ │  │  └─────────────── permissões de TODO O RESTO (others)
│ │  └────────────────── permissões do GRUPO
│ └───────────────────── permissões do DONO (user)
└─────────────────────── tipo: - arquivo, d diretório, l link
```

A **primeira letra** é o tipo. As **nove seguintes** são **três trios**, na ordem **dono, grupo, outros**; em cada trio, **r** (read), **w** (write) e **x** (execute). A letra significa "tem"; o `-` significa "não tem". Em **diretório**: **r** é **listar** o conteúdo, **w** é **criar e apagar** dentro dele, **x** é **entrar** (`cd`). Sem o `x`, o `cd` dá `Permission denied`.

7.3 - O cálculo do chmod

Na forma numérica, **cada letra vale um número**, e é o binário da Aula 03 de novo: cada letra é **um bit** (`rwx` = `111`).

| Letra | Valor | Bit |
| --- | --- | --- |
| **r** | **4** | `100` |
| **w** | **2** | `010` |
| **x** | **1** | `001` |
| **-** | **0** | `000` |

**Regra:** para cada trio, **somam-se os valores das letras presentes**. Resultam **três algarismos**, um por trio, **sempre na ordem dono, grupo, outros**.

| Trio | Conta | Número |
| --- | --- | --- |
| `rwx` | 4 + 2 + 1 | **7** |
| `rw-` | 4 + 2 | **6** |
| `r-x` | 4 + 1 | **5** |
| `r--` | 4 | **4** |
| `-wx` | 2 + 1 | **3** |
| `-w-` | 2 | **2** |
| `--x` | 1 | **1** |
| `---` | 0 | **0** |

Decore a tabela pelo **cálculo**, não pela memória: o **7** é tudo (4+2+1); o **6** é tudo menos executar; o **5** é tudo menos escrever; o **4** é só ler.

**Das letras para o número.** Passo a passo com `-rwxr-xr--`: separe os trios (`rwx`, `r-x`, `r--`); some cada um (7, 5 e 4); junte os algarismos: **`754`**.

**Do número para as letras.** Com `640`: decomponha cada algarismo em 4, 2 e 1. O **6** é 4+2, logo `rw-`. O **4** é só `r--`. O **0** é `---`. Resultado: **`rw-r-----`**. Truque: para decompor, pergunte "cabe o 4?", depois "cabe o 2?", depois "cabe o 1?", subtraindo a cada vez. Exemplo com 5: cabe o 4 (sobra 1); não cabe o 2; cabe o 1; logo `r-x`.

**Exercícios resolvidos (letras para número):**

| Permissão | Conta por trio | Número |
| --- | --- | --- |
| `rwxr-xr-x` | 7, 5, 5 | **755** (padrão de scripts e diretórios) |
| `rw-r--r--` | 6, 4, 4 | **644** (padrão de arquivos comuns) |
| `rw-------` | 6, 0, 0 | **600** (chave SSH privada) |
| `rwx------` | 7, 0, 0 | **700** |
| `rw-rw-r--` | 6, 6, 4 | **664** |
| `rwxrwxrwx` | 7, 7, 7 | **777** (libera tudo: brecha de segurança) |
| `rwxr-x---` | 7, 5, 0 | **750** |
| `rwx--x--x` | 7, 1, 1 | **711** |

**Exercícios resolvidos (número para letras):**

| Número | Decomposição | Letras |
| --- | --- | --- |
| **755** | 7=4+2+1, 5=4+1, 5=4+1 | `rwxr-xr-x` |
| **644** | 6=4+2, 4, 4 | `rw-r--r--` |
| **750** | 7, 5=4+1, 0 | `rwxr-x---` |
| **421** | 4, 2, 1 | `r---w---x` |
| **705** | 7, 0, 5=4+1 | `rwx---r-x` |
| **333** | 3=2+1 em todos | `-wx-wx-wx` |

**Forma simbólica.** Diz **quem** (`u` dono, `g` grupo, `o` outros, `a` todos) e **o que** acrescentar (`+`) ou tirar (`-`). Para o cálculo cair no número, parta das letras atuais, aplique a mudança e **some de novo**:

| Estado inicial | Comando | Passo | Resultado |
| --- | --- | --- | --- |
| `644` (`rw-r--r--`) | `chmod u+x` | dono ganha x: 6+1 = 7 | **744** |
| `644` | `chmod a+x` | todos ganham x: 7, 5, 5 | **755** |
| `644` | `chmod g+w` | grupo ganha w: 4+2 = 6 | **664** |
| `775` | `chmod g-w` | grupo perde w: 7-2 = 5 | **755** |
| `755` | `chmod o-rwx` | outros perdem tudo: 0 | **750** |
| `755` | `chmod go-rwx` | grupo e outros perdem tudo | **700** |
| `777` | `chmod o-w` | outros perdem w: 7-2 = 5 | **775** |

```bash
# Sem o x, o sistema se recusa a executar o arquivo.
./deploy.sh
# bash: ./deploy.sh: Permission denied

# u+x: acrescenta (+) a permissão de executar (x) ao dono (u).
chmod u+x deploy.sh

# 755 = rwx (dono) r-x (grupo) r-x (outros).
chmod 755 deploy.sh

# 600: SÓ o dono lê e escreve. A chave SSH privada exige isso.
chmod 600 ~/.ssh/id_ed25519

# -R aplica em TUDO dentro do diretório.
chmod -R 755 projetos
```

Dois cuidados: o SSH **recusa uma chave privada com permissão aberta demais** (`UNPROTECTED PRIVATE KEY FILE`) e a solução é `chmod 600`; e o `chmod -R 777` ("libera tudo") **abre uma brecha de segurança**. Entenda **quem** precisa de **qual** permissão e dê só ela.

7.4 - chown

O **`chown`** (*change owner*) troca o **usuário** e o **grupo** donos; como mexe em quem manda no arquivo, normalmente exige `sudo`. **`chmod` muda o que se pode fazer; `chown` muda quem é o dono.** A sintaxe é `chown usuário:grupo arquivo`.

```bash
# Muda o dono E o grupo de uma vez.
sudo chown luan:dev deploy.sh

# Só o dono (sem os dois pontos).
sudo chown maria deploy.sh

# Só o grupo (dois pontos na frente).
sudo chown :dev deploy.sh

# -R aplica em tudo dentro do diretório.
sudo chown -R luan:dev projetos
```

O erro clássico: rodar um comando com `sudo` **cria arquivos cujo dono é o root**, e o usuário comum **não consegue editar nem apagar**. A solução é devolver o dono: `sudo chown -R seu-usuario:seu-usuario pasta`. Para adicionar alguém a um grupo: `sudo usermod -aG dev maria` (o `-a` **acrescenta** sem tirar dos outros grupos).

8 - Git: clone, pull, fork e Pull Request (Aulas 05 e 12)

8.1 - Clone x pull

O **`git clone`** é o comando da **primeira vez**: baixa o repositório remoto **inteiro** (todo o histórico), cria a pasta local e já deixa o `origin` configurado. O **`git pull`** é o do **dia a dia**: traz para a máquina os **commits novos** do remote. O **`git push`** faz o caminho oposto: **envia** os seus commits. Resumo: **clone uma vez, pull sempre, push para enviar**.

| Comando | Quando | O que faz |
| --- | --- | --- |
| `git clone <url>` | **Primeira vez**, a pasta ainda não existe | Baixa tudo e cria a cópia local |
| `git pull` | Dia a dia | **Traz** os commits novos do remote |
| `git push` | Dia a dia | **Envia** os seus commits ao remote |

8.2 - Por que existe o fork

O repositório da disciplina **pertence à conta do professor**. Qualquer pessoa pode **ler e clonar** (é público), mas **só o dono e os colaboradores convidados podem escrever**. Se você clona direto e dá `git push`, o GitHub **recusa** (erro 403), e isso é o desejado: ninguém, exceto o professor, escreve no `main` dele. Como contribuir com um projeto que não é seu? **Fork e Pull Request.**

8.3 - Fork

O **fork** é um **botão do GitHub, não um comando do Git**: cria **uma cópia do repositório do professor dentro da sua conta**, com todo o histórico, e **essa cópia é sua**, com permissão de escrita. Para não confundir:

| | **Fork** | **Clone** |
| --- | --- | --- |
| **Onde acontece** | **No GitHub**, de uma conta para outra | Entre o **GitHub e a sua máquina** |
| **É comando do Git?** | **Não**, é recurso do GitHub | **Sim**, `git clone` |
| **O que gera** | Seu repositório na **nuvem** | Uma pasta **local** |

O caminho completo é: **fork** (professor → você, no GitHub), depois **clone** (seu fork → seu computador). O fork **lembra de onde veio**, mas **não se atualiza sozinho**: quando o professor publicar aula nova, o seu fork continua na antiga até você pedir o **sync**.

Com o fork, a máquina passa a ter **dois remotes**:

| Remote | Aponta para | Para quê |
| --- | --- | --- |
| `origin` | O **seu fork** | **Escrever** (`push`) |
| `upstream` | O repositório do **professor** | **Ler** (`pull`) |

```bash
# 1. no navegador: botão Fork no repositório do professor.

# 2. clona o SEU fork (troque SEU-USUARIO).
git clone git@github.com:SEU-USUARIO/unifaat-es-2026.git
cd unifaat-es-2026

# 3. cadastra o repositório do professor como upstream (só para ler).
git remote add upstream git@github.com:luan-tavares/unifaat-es-2026.git

# 4. confere: origin = seu fork, upstream = professor.
git remote -v

# 5. sync: traz as aulas novas do professor; --ff-only recusa se o main divergiu.
git switch main
git pull --ff-only upstream main
```

O `pull` tem um **destino escolhido** (remote e branch), igual ao `push`. O `--ff-only` é a proteção: o seu `main` deve ser **só uma cópia do professor**, onde ninguém commita.

8.4 - Pull Request

Você **não envia nada ao `main` do professor**, porque não tem permissão. O ciclo de cada trabalho é:

```bash
# 1. galho novo a partir do main atualizado.
git switch -c RA-tf-NN

# 2. commita o trabalho NESSE galho.
git add .
git commit -m "TF NN"

# 3. envia o galho para o SEU fork (origin): aqui há permissão.
git push -u origin RA-tf-NN

# 4. no GitHub, abre o Pull Request (segunda etapa, no site).
```

O **Pull Request (PR)** é, literalmente, um **pedido**: "professor, **puxe** este galho do meu fork para o seu repositório". Ele **não altera nada sozinho**; abre uma página onde o professor vê as diferenças, comenta linha a linha e decide. Por isso o PR é a **ponte** entre o seu repositório (onde você manda) e o do professor (onde só o professor manda). Pontos que caem em prova:

- **O PR não é um comando do Git.** Ele não existe dentro do `.git`: é um **recurso do GitHub**. O `git push` só leva os commits ao fork; abrir o pedido é uma **segunda etapa**, feita no site (banner **Compare & pull request**).
- Na tela do PR, a **base** é **para onde** vai (`luan-tavares/unifaat-es-2026`, `main`) e a **head** é **de onde** vem (seu fork, seu galho).
- **Novos commits** enviados ao mesmo galho **entram no mesmo PR** automaticamente.
- Na disciplina, o PR **nunca é mesclado**: ele é **a entrega**, o registro de que o trabalho existe. O TF só vale **se o PR aparecer** na lista do professor.
- O **merge** junta duas linhas de trabalho; quando duas linhas mexem no mesmo trecho, há **conflito**, e a resolução é humana.

8.5 - Resumo do fluxo

```text
repositório do professor (upstream)
        │   ① fork (GitHub)
        ▼
seu fork na nuvem (origin) ──② clone──▶ sua máquina
        ▲                                   │
        │   ③ push (branch RA-tf-NN)        │
        └───────────────────────────────────┘
        │
        ▼   ④ Pull Request (GitHub): "puxe meu galho"
repositório do professor
```

9 - Pegadinhas de prova

- **Classe x objeto:** a classe é o molde; o objeto é o dado criado dele. Ninguém "come a forma do bolo".
- **Privado em Python:** não é um cofre; é renomeação (*name mangling*). Protegido (`_nome`) é só convenção.
- **Sobrecarga:** o Python **não tem**; a última definição substitui a anterior.
- **Herança x composição:** "é um" é herança, "tem um" é composição.
- **Lista x tupla:** a tupla é imutável, mas se guardar uma lista, a lista continua mutável por dentro.
- **`b = a` com lista:** não copia; são dois nomes para o mesmo objeto (`is` dá `True`).
- **Stack x heap:** a stack guarda os frames das chamadas (LIFO, some com a função); o heap guarda os objetos (por endereço). O **heap da memória não é a estrutura heap**.
- **Call stack:** é a estrutura **pilha** aplicada às chamadas; a última função chamada é a primeira a terminar, e recursão sem parada estoura a pilha.
- **Pilha x fila:** LIFO x FIFO; `pop(0)` em lista é O(n), por isso a fila usa `deque`.
- **Árvore x grafo:** a árvore é um grafo sem ciclos e com um pai por nó; o Git é um DAG.
- **Calistenia:** as regras são **exercício**, não lei; "sem `else`" não proíbe decisão, empurra para guarda, valor padrão ou polimorfismo.
- **`update` x `upgrade`:** `update` atualiza o **catálogo**; `upgrade` atualiza os **programas**.
- **Receita x prato:** `requirements.txt` vai para o Git; `.venv` vai para o `.gitignore`.
- **`chmod` x `chown`:** o primeiro muda **permissões**; o segundo muda o **dono**.
- **Ordem do chmod:** dono, grupo, outros. `chmod 741` não é `chmod 147`.
- **Fork x clone:** fork é no GitHub (conta para conta); clone é GitHub para a máquina.
- **PR:** não é comando do Git, não altera nada sozinho e, na disciplina, nunca é mesclado.

10 - Treino de cálculo do chmod (faça sem olhar)

Tape a coluna da direita e resolva. Em todas, o método é o mesmo: **separe em trios, some 4, 2 e 1, junte os três algarismos (dono, grupo, outros)**.

| # | Enunciado | Resposta | Conta |
| --- | --- | --- | --- |
| 1 | `rwxr-x--x` em número | **751** | 7 (rwx), 5 (r-x), 1 (--x) |
| 2 | `640` em letras | **`rw-r-----`** | 6=4+2, 4, 0 |
| 3 | `777` em letras | **`rwxrwxrwx`** | 7=4+2+1 nos três |
| 4 | `rw-rw----` em número | **660** | 6, 6, 0 |
| 5 | `100` em letras | **`--x------`** | 1=x só no dono |
| 6 | `755` depois de `chmod g-x` | **745** | grupo: r-x menos x = r-- = 4 |
| 7 | `600` depois de `chmod u+x` | **700** | dono: 6+1 = 7 |
| 8 | `644` depois de `chmod a+w` | **666** | 4+2 em cada trio |
| 9 | `750` depois de `chmod o+r` | **754** | outros: 0+4 = 4 |
| 10 | Dono lê e escreve, grupo só lê, outros nada | **640** | 6, 4, 0 |
| 11 | Script que o dono edita e executa, e grupo e outros só leem e executam | **755** | 7, 5, 5 |
| 12 | Chave SSH privada: só o dono lê e escreve | **600** | 6, 0, 0 |
| 13 | `chmod 421` (leia o resultado) | **`r---w---x`** | 4=r, 2=w, 1=x |
| 14 | `chmod 777` depois `chmod go-w` | **755** | grupo e outros: 7-2 = 5 |

Treino de `chown`: `sudo chown :dev x` muda **só o grupo**; `sudo chown maria x` muda **só o dono**; `sudo chown maria:dev x` muda **os dois**; `-R` faz em tudo dentro da pasta.

11 - Questões dissertativas de treino

Na prova, **mostre o raciocínio**: nas contas, resposta sem os passos não pontua. Como a prova é **escrita no papel**, nenhuma questão pede para escrever código: os trechos são **curtos** e o que se pede é **ler, prever a saída, identificar e explicar**. Seguem sete enunciados com **resposta-modelo**; tente responder por escrito antes de ler.

**Dissertativa 1.** Explique os três pilares da orientação a objetos e dê um exemplo de cada. **Modelo:** o **encapsulamento** agrupa dados e métodos e controla o acesso (a `Conta` com `__saldo` privado e o método `sacar()`, de modo que a classe pode mudar por dentro sem quebrar quem a usa). A **herança** reaproveita e especializa, na relação "é um" (`Arquivo` e `Pasta` herdam de `Item`). O **polimorfismo** é a mesma chamada com comportamentos diferentes (`tamanho()` do arquivo devolve os bytes, o da pasta soma os filhos, sem `if` perguntando o tipo). Nos três há **abstração**: recortar o essencial e ignorar o detalhe.

**Dissertativa 2.** Compare pilha e fila: regra, comandos, um exemplo de cada e o custo das operações. **Modelo:** a **pilha** é LIFO (último a entrar, primeiro a sair), com empilhar e desempilhar numa ponta só (Ctrl+Z, pilha de chamadas); as operações no topo são O(1) e ler o fundo é O(n). A **fila** é FIFO (primeiro a entrar, primeiro a sair), com enfileirar no fim e desenfileirar no começo (fila de impressão); com `deque` as duas pontas são O(1), enquanto `lista.pop(0)` seria O(n) porque desloca todos os itens.

**Dissertativa 3.** Por que se roda `apt update` antes de `apt upgrade`, e como o `apt` sabe que um pacote mudou sem abrir cada programa? **Modelo:** o `update` baixa o **catálogo** (índices com versão e hash de cada pacote, assinados); sem ele o `apt` enxerga a lista antiga e não sabe que há versão nova. Se o hash de um índice mudou, algum pacote foi atualizado; o `apt` compara a versão listada com a instalada. O `upgrade` baixa só os pacotes com versão nova e **confere o hash** de cada arquivo: se não bater, o arquivo está corrompido ou adulterado e a instalação é recusada.

**Dissertativa 4.** Um arquivo `rw-r--r--` precisa virar um script que o **dono** e o **grupo** executam, e do qual os **outros** não podem nem ler. Dê o modo final em número e dois comandos `chmod` possíveis. **Modelo:** estado inicial 644. Final desejado: dono `rwx` (7), grupo `r-x` (5), outros `---` (0), ou seja **750**. Numérico: `chmod 750 arquivo`. Simbólico: `chmod u+x,g+x,o-r arquivo` (dono 6+1=7; grupo 4+1=5; outros 4-4=0).

**Dissertativa 5.** Explique o caminho do fork ao Pull Request e diga por que não se dá `push` direto no repositório do professor. **Modelo:** o repositório é do professor e só ele (e colaboradores) escreve; um `push` direto toma erro 403. O aluno faz o **fork** no GitHub (cópia na sua conta, com permissão de escrita), **clona** o seu fork (`origin`), cadastra o do professor como `upstream` (só leitura) e faz o **sync** com `git pull --ff-only upstream main`. Cria uma branch (`git switch -c RA-tf-NN`), commita, envia ao **seu** fork (`git push -u origin RA-tf-NN`) e abre o **Pull Request** no GitHub: um pedido para o professor puxar aquele galho. O PR não é comando do Git, não altera nada sozinho e, na disciplina, é a entrega e nunca é mesclado.

**Dissertativa 6.** O trecho abaixo viola uma regra do Object Calisthenics. Diga qual e explique, em palavras, como corrigir (não é preciso reescrever o código).

```python
def liberar(existe, pago):
    if existe:
        if pago:
            return "liberado"
    return "negado"
```

**Modelo:** viola o **ponto 1** (um nível de indentação por método): os `if` aninhados formam o **código hadouken**. A correção é o ***fail first***: testar primeiro o que está errado e **sair cedo** (`if not existe: return "negado"`, depois o mesmo para `pago`), deixando o caminho feliz no fim, no nível 1. De quebra, não há `else` em nenhum dos dois, o que também respeita o **ponto 2**.

**Dissertativa 7.** Explique a diferença entre stack e heap, onde ficam um primitivo e uma referência, e como a call stack se liga à estrutura de dados pilha. **Modelo:** a **stack** guarda os frames das chamadas (parâmetros e variáveis locais), é LIFO e cada frame some quando a função termina; o **heap** guarda os objetos, acessados por endereço, e um objeto vive enquanto houver referência para ele. O **primitivo** guarda o valor na própria variável (na stack); a **referência** é uma variável na stack com o **endereço** de um objeto no heap, e por isso `b = a` cria dois nomes para o mesmo objeto. A **call stack é a estrutura pilha aplicada às chamadas**: chamar empilha um frame, retornar desempilha, o topo é a função em execução e a última chamada é a primeira a terminar (por isso a recursão sem parada estoura a pilha).

12 - Checklist final: você sabe explicar e calcular?

Marque mentalmente. O que ficar sem marca é o que estudar hoje.

- Diferencio **classe, objeto, propriedade e método**, e explico o `self` e o `__init__`.
- Diferencio **"é um" (herança)** de **"tem um" (composição)**.
- Explico **encapsulamento, herança e polimorfismo** com exemplo, e digo onde está a **abstração**.
- Sei o que é **interface** e por que ela é a abstração "nua".
- Sei que o **Python não tem sobrecarga**, que `_x` é convenção e `__x` é *name mangling*.
- Diferencio **primitivo de referência** e prevejo a saída de `b = a` com lista.
- Explico **stack e heap**, onde vive cada coisa e por que o objeto sobrevive ao frame.
- Ligo a **call stack** à **estrutura pilha** e explico a recursão que estoura.
- Sei **lista, tupla e dicionário**: quando usar cada um e o custo (O(1) x O(n)).
- Explico **pilha (LIFO)**, **fila (FIFO)**, **árvore** e **grafo**, e por que o Git é um DAG.
- Reconheço as **sete regras do Object Calisthenics** num trecho de código.
- Explico a **árvore de dependências** e o que o gerenciador de pacotes faz por mim.
- Diferencio `apt update` de `apt upgrade` e sei a **ordem** e o papel do **hash**.
- Explico **venv, `requirements.txt` e `.gitignore`** (receita x prato) e o erro `externally-managed-environment`.
- **Calculo o chmod** nos dois sentidos (letras para número e número para letras) e resolvo `u+x`, `g-w`, `o-rwx`.
- Sei a **ordem dono, grupo, outros** e o que `r`, `w`, `x` significam em **diretório**.
- Uso o **chown** (`usuário:grupo`, `-R`, `sudo`) e sei quando ele é necessário.
- Diferencio **clone, pull e push**, **fork de clone**, e explico o **Pull Request** com `origin` e `upstream`.

13 - Conclusão

O bimestre foi uma escada. Primeiro, o **objeto**: dados e comportamento juntos, criados de um molde pelo construtor. Depois, os **pilares**: esconder com o encapsulamento, reaproveitar com a herança, variar com o polimorfismo, e a abstração costurando os três até aparecer nua na interface. A seguir, as **estruturas de dados**: tipo e estrutura, valor x referência, lista, tupla e dicionário, e pilha, fila, árvore e grafo construídos por cima, sempre com a pergunta "o que lê rápido, o que escreve rápido, e qual é o preço?". O **Object Calisthenics** treinou o código para ser modular. Do lado do ambiente, o **gerenciador de dependências** (do sistema e da linguagem) resolve a árvore inteira, o **venv** isola e o **requirements.txt** reproduz; as **permissões** se calculam somando 4, 2 e 1 por trio, e o `chown` decide quem é o dono. E, por fim, o **Git em equipe**: clone para começar, pull para atualizar, fork para ter um repositório seu, e Pull Request para pedir que o professor puxe o seu galho.

Boa prova.

14 - Referências

Python Software Foundation — Tutorial de Python: Classes (https://docs.python.org/pt-br/3/tutorial/classes.html)
Python Software Foundation — Tutorial de Python: Estruturas de dados (https://docs.python.org/pt-br/3/tutorial/datastructures.html)
Python Software Foundation — venv: criação de ambientes virtuais (https://docs.python.org/pt-br/3/library/venv.html)
Python Software Foundation — Biblioteca padrão: `abc`, classes base abstratas (https://docs.python.org/pt-br/3/library/abc.html)
PEP 668 — Marking Python base environments as "externally managed" (https://peps.python.org/pep-0668/)
Jeff Bay — Object Calisthenics, em The ThoughtWorks Anthology (Pragmatic Bookshelf, 2008)
Debian — Manual de referência do Debian: gerenciamento de pacotes (https://www.debian.org/doc/manuals/debian-reference/)
Linux man-pages — chmod(1), chown(1), ls(1) (https://man7.org/linux/man-pages/)
GitHub Docs — Sobre forks e sobre pull requests (https://docs.github.com/pt)
Material de aulas anteriores: Aula 05 (Git e GitHub), Aulas 07 a 12 e Aula 14 (Linux Básico).



Questões do TA:



QUESTÃO 1
Sobre a relação entre classe e objeto em Python, é correto afirmar que:

A) O objeto é o molde, e a classe é o dado criado a partir dele.

B) Cada classe só pode gerar um objeto, e por isso `ana` e `bruno` precisam de classes diferentes.

C) A classe é o molde que define propriedades e métodos, e o objeto (instância) é o dado criado a partir dele, com os seus próprios valores.

D) Classe e objeto são sinônimos: a diferença é só o nome usado em cada linguagem.

E) O objeto só existe depois de criar uma `struct` em C, porque o Python não tem classes.

Gabarito: C)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 2
Em `ana.adicionar_nota(8)`, qual é o papel do parâmetro `self` dentro do método?

A) Ele guarda o valor 8 que foi passado na chamada.

B) Ele aponta para o próprio objeto que chamou o método (`ana`), e por isso `self.notas` é a lista da Ana e não a de outro aluno.

C) Ele é uma palavra reservada que cria uma nova classe a cada chamada.

D) Ele aponta sempre para o primeiro objeto criado da classe.

E) Ele só é necessário em métodos que não têm retorno.

Gabarito: B)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 3
Sobre os modificadores de acesso em Python, é correto afirmar que:

A) `self._nome` é privado e o Python proíbe o acesso de fora, como o `private` do Java.

B) `self.__nome` é impossível de acessar de fora, sob qualquer circunstância.

C) O Python não tem nenhum recurso para restringir acesso, então o encapsulamento é impossível.

D) `self._nome` é protegido apenas por convenção, e `self.__nome` é privado por renomeação (*name mangling*), o que dificulta mas não impede o acesso de quem conhece a regra.

E) Em Python, todo atributo é privado por padrão.

Gabarito: D)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 4
A classe `Filha` herda de `Mae` e sobrescreve o método `falar()`: o da `Mae` devolve "Mae" e o da `Filha` devolve "Filha". Um laço percorre a lista `[Mae(), Filha()]` e chama `falar()` em cada objeto. Qual é a saída e qual pilar ela ilustra?

A) `Mae` e depois `Filha`, polimorfismo: a mesma chamada `falar()` produz comportamentos diferentes conforme o objeto que responde.

B) `Mae` e depois `Mae`, herança: a filha não pode alterar métodos da mãe.

C) `Filha` e depois `Filha`, encapsulamento: o método da filha esconde o da mãe.

D) `Mae` e depois `Filha`, encapsulamento: o método `falar` é privado.

E) `TypeError`, porque o Python não permite métodos com o mesmo nome em classes diferentes.

Gabarito: A)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 5
Uma `Turma` guarda um `Professor` e uma lista de `Aluno`. Sobre os relacionamentos e a herança, é correto afirmar que:

A) `Turma` deve herdar de `Professor`, porque os dois aparecem juntos no sistema.

B) A relação entre `Turma` e `Professor` é "é um", e por isso se usa herança.

C) A herança deve ser usada sempre que dois objetos se relacionam, para evitar repetir código.

D) O Python não permite que um objeto guarde outro objeto numa propriedade.

E) A relação entre `Turma` e `Professor` é "tem um" (composição ou associação), e a herança é reservada para a relação "é um", como `Arquivo` é um `Item`.

Gabarito: E)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 6
Uma pilha começa vazia e recebe, em ordem, as operações: empilhar 1, empilhar 2, empilhar 3, desempilhar, empilhar 4, desempilhar. Qual é o conteúdo final da pilha (da base para o topo) e por que a pilha segue essa ordem?

A) `[1, 2, 3]`, porque a pilha é FIFO.

B) `[1, 2]`, porque a pilha é LIFO: o último a entrar é o primeiro a sair (saíram o 3 e depois o 4).

C) `[4]`, porque desempilhar apaga tudo o que veio antes.

D) `[2, 3]`, porque a pilha remove sempre o primeiro elemento que entrou.

E) `[1, 4]`, porque o `desempilhar` retira o elemento do meio.

Gabarito: B)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 7
Um sistema precisa achar o cadastro de um aluno a partir do RA, entre milhões de registros, no menor número de passos. Qual estrutura nativa do Python é a mais adequada, e por quê?

A) A lista, porque a leitura por posição é O(1) e o RA funciona como posição.

B) A tupla, porque é imutável e portanto mais rápida para qualquer busca.

C) A lista ordenada, porque a busca por valor em lista é sempre O(1).

D) O dicionário, porque a busca por chave é O(1): a função de *hash* indica direto onde o valor está, sem percorrer os itens.

E) A pilha, porque o último cadastro inserido é sempre o procurado.

Gabarito: D)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 8
Considere o código:

```python
a = [1, 2]
b = a
b.append(3)
c = a.copy()
c.append(4)
print(a, c, a is b, a is c)
```

Qual é a saída?

A) `[1, 2] [1, 2, 3, 4] False False`

B) `[1, 2, 3] [1, 2, 3] True True`

C) `[1, 2, 3] [1, 2, 3, 4] True False`

D) `[1, 2, 3, 4] [1, 2, 3, 4] True True`

E) `[1, 2] [1, 2, 4] False False`

Gabarito: C)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 9
A linha `print(arquivo.pai.pai.pai.nome)` viola qual regra do Object Calisthenics, e qual é a correção?

A) A regra do **um ponto por linha** (Lei de Demeter): cada ponto a mais depende da estrutura interna de outro objeto; a correção é pedir ao vizinho direto, como `arquivo.disco()`.

B) A regra de **não usar `else`**; a correção é reescrever com `elif`.

C) A regra da **coleção de primeira classe**; a correção é trocar a lista por uma tupla.

D) A regra das **entidades pequenas**; a correção é aumentar a classe para ter mais variáveis.

E) A regra da **obsessão por primitivos**; a correção é trocar o nome por um número.

Gabarito: A)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 10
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

C) Criar uma segunda função com o mesmo nome, porque o Python aceita sobrecarga.

D) Tirar o `return` e imprimir o resultado com `print`.

E) Definir o valor padrão antes do `if` (`resultado = "reprovado"`) e deixar o `if` só sobrescrever quando `media >= 6`, ou usar retornos antecipados.

Gabarito: E)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 11
Qual é a diferença entre `sudo apt update` e `sudo apt upgrade`, e em que ordem devem ser usados?

A) São sinônimos: ambos instalam as versões novas dos programas.

B) O `update` atualiza a lista (o catálogo) de pacotes disponíveis, sem alterar programas; o `upgrade` instala as versões novas dos pacotes já instalados. Primeiro `update`, depois `upgrade`.

C) O `upgrade` atualiza o catálogo, e o `update` instala as versões novas; a ordem é indiferente.

D) O `update` remove os pacotes antigos, e o `upgrade` baixa o Ubuntu inteiro de novo.

E) O `update` só funciona no Windows, e o `upgrade` só no Linux.

Gabarito: B)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 12
Ao tentar rodar `pip install requests` no Python do sistema do Ubuntu, aparece `externally-managed-environment`. Para trabalhar corretamente, o que se deve fazer, e o que vai para o Git?

A) Rodar `sudo chmod 777` no Python do sistema e repetir o comando; a pasta `.venv` vai para o Git.

B) Desinstalar o Python do sistema; o `requirements.txt` não vai para o Git.

C) Usar `pip` com `sudo` para sobrescrever; vai para o Git a pasta `.venv` inteira.

D) Criar e ativar um ambiente virtual (`python3 -m venv .venv` e `source .venv/bin/activate`) e instalar dentro dele; o `requirements.txt` (a receita) vai para o Git e a `.venv` (o prato pronto) vai para o `.gitignore`.

E) Trocar de distro, porque o `pip` só funciona no Arch; nada vai para o Git.

Gabarito: D)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 13
Um arquivo aparece no `ls -la` com as permissões `-rwxr-x---`. Qual é o modo numérico equivalente e quem pode fazer o quê?

A) `705`: o dono lê e executa, e o resto pode escrever.

B) `570`: o grupo tem tudo, e o dono não escreve.

C) `750`: o dono lê, escreve e executa (4+2+1=7); o grupo lê e executa (4+1=5); os outros não têm nenhuma permissão (0).

D) `755`: dono, grupo e outros leem e executam.

E) `640`: o dono lê e escreve, e o grupo só lê.

Gabarito: C)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 14
Um arquivo está com modo `644`. Depois de `chmod u+x arquivo`, qual é o novo modo, em número e em letras?

A) `744`, ou `rwxr--r--`: o dono ganhou o `x` (6+1=7), e grupo e outros ficaram como estavam.

B) `755`, ou `rwxr-xr-x`: todos ganharam o `x`.

C) `654`, ou `rw-r-xr--`: o grupo ganhou o `x`.

D) `645`, ou `rw-r--r-x`: os outros ganharam o `x`.

E) `444`, ou `r--r--r--`: o dono perdeu a escrita.

Gabarito: A)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 15
Depois de rodar um comando com `sudo`, os arquivos da pasta `projetos` ficaram com o root como dono, e o usuário `maria` não consegue editá-los. Qual comando devolve o dono e o grupo `maria` em tudo dentro da pasta?

A) `chmod -R maria:maria projetos`

B) `sudo chmod 600 projetos`

C) `sudo usermod -aG maria projetos`

D) `chown projetos maria:maria`

E) `sudo chown -R maria:maria projetos`

Gabarito: E)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 16
Um aluno clona direto o repositório do professor e tenta `git push` no `main`, mas o GitHub recusa com erro 403. Qual é a forma correta de contribuir, e qual é a diferença entre fork e clone?

A) Pedir a senha do professor; fork e clone são o mesmo comando com nomes diferentes.

B) Fazer um fork (copia o repositório do professor para a sua conta, no GitHub), clonar o seu fork, trabalhar em uma branch própria e abrir um Pull Request; o fork acontece no GitHub entre contas, e o clone, entre o GitHub e a máquina.

C) Apagar a pasta e clonar de novo até o push ser aceito.

D) Usar `git push --force`, que ignora a permissão do repositório.

E) Fazer `git pull` no `main` do professor, que envia as alterações em vez de baixá-las.

Gabarito: B)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 17
Sobre o Pull Request (PR), é correto afirmar que:

A) É um comando do Git, o `git pull-request`, que envia o código direto ao `main` do professor.

B) É o mesmo que o `git merge`: ele junta os galhos assim que é aberto.

C) É o `git clone` de um repositório que não é seu.

D) É um recurso do GitHub, e não do Git: um pedido para que o dono do repositório puxe o seu galho; não altera nada sozinho, e os novos commits enviados ao mesmo galho entram no mesmo PR.

E) É criado automaticamente pelo `git push` em qualquer repositório.

Gabarito: D)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 18
Quais são os papéis dos remotes `origin` e `upstream` em um repositório clonado a partir de um fork, e qual comando traz as aulas novas do professor sem criar commit de merge?

A) `origin` é o professor e `upstream` é o seu fork; o comando é `git push --force upstream main`.

B) Os dois apontam para o seu fork; o comando é `git clone upstream`.

C) `origin` é o seu fork (onde se escreve, com `push`) e `upstream` é o repositório do professor (de onde se lê, com `pull`); o comando é `git pull --ff-only upstream main`.

D) `origin` é a sua máquina e `upstream` é o GitHub; o comando é `git fork upstream`.

E) Os dois apontam para o professor; o comando é `git remote remove origin`.

Gabarito: C)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 19
Sobre stack e heap, e sobre primitivos e referências, é correto afirmar que:

A) O heap guarda os frames das chamadas de função, e a stack guarda os objetos de vida longa.

B) A stack e o heap são a mesma região de memória, com nomes diferentes em cada linguagem.

C) Uma referência guarda o valor do objeto dentro da própria variável, e por isso `b = a` copia o objeto inteiro.

D) O heap da memória é a estrutura de dados *heap* (árvore de prioridade), usada para organizar a stack.

E) A stack guarda os frames das chamadas (parâmetros e variáveis locais) e o frame some quando a função retorna; o heap guarda os objetos, acessados por endereço, e uma referência é uma variável na stack que guarda o endereço de um objeto no heap.

Gabarito: E)

Misturar as alternativas? (x ) Sim (  ) Não



QUESTÃO 20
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

Gabarito: A)

Misturar as alternativas? (x ) Sim (  ) Não
