# Revisão (simulado)

**TF da Aula 15 · Engenharia de Software · UNIFAAT 2026.2 · Prof. Luan Lourenço**

Este arquivo é a descrição do TF. Link deste TF (por extenso):
https://github.com/luan-tavares/unifaat-es-2026/tree/main/aula-15-revisao

---

## Contexto

O TF desta aula é o **simulado da prova do 2º bimestre**, sobre as **Aulas 07 a 14**: orientação a
objetos e os pilares, stack e heap, estruturas de dados, Object Calisthenics, gerenciador de
dependências, `chmod` e `chown` (com o cálculo) e Git em equipe (clone, pull, fork e Pull Request).

São **20 questões objetivas** (você escreve a letra) e **7 dissertativas** (você escreve em texto
corrido, com as suas palavras; nas contas, mostre o raciocínio). **Não há prints nem comandos para
rodar**: só o arquivo de respostas. Resolva **sem consultar**, porque a prova é **escrita no papel**
e este é o seu treino.

A entrega é a mesma das Aulas 12, 13 e 14: o **Pull Request**. Não há formulário: o seu TF só existe
se o seu PR aparecer no repositório do professor.

Se ainda está inseguro com fork, branch e PR, siga o passo a passo abaixo com calma. Os erros
comuns (como o `403` no `push`) estão em `git-fluxo/index.html`, na raiz do repositório.

## Padronização dos nomes (decore, é isso que o professor procura)

Troque `6325000` pelo **seu RA** em todos os lugares:

| O quê                  | Padrão                          | Exemplo                                                      |
| ---------------------- | ------------------------------- | ------------------------------------------------------------ |
| Branch                 | `RA-tf-15`                      | `6325000-tf-15`                                              |
| **Diretório do TF**    | `tf15-RA-nome/`                 | `tf15-6325000-maria-da-silva/`                               |
| Arquivo de resposta    | `tf15-RA-nome.md` (dentro dele) | `tf15-6325000-maria-da-silva/tf15-6325000-maria-da-silva.md` |
| Mensagem do commit     | `TF-15`                         | `TF-15`                                                      |
| Título do PR           | `TF-15 · RA · Nome`             | `TF-15 · 6325000 · Maria da Silva`                           |

Nos nomes do diretório e dos arquivos: tudo minúsculo, sem espaço e sem acento, com hífen entre as
palavras (`tf15`, o RA e o seu nome). O diretório do TF fica **na raiz** do repositório.

## Passo a passo

### 1. Você já tem o repositório na sua máquina? Então é só `pull`

Todos trabalham no **mesmo repositório**. Quem fez os TFs anteriores **já tem o clone e o
`upstream`**: não clone de novo, **atualize** com `pull`. Entre na pasta do repositório e confira:

```bash
cd unifaat-es-2026

# confere: origin = seu fork, upstream = professor
git remote -v
```

Se aparecerem `origin` (o seu fork) e `upstream` (o do professor), pule para o passo 2.

**Só se você ainda não tem o repositório localmente**, faça uma vez só:

1. Chave SSH cadastrada no GitHub (Aula 05), testada com `ssh -T git@github.com`.
2. **Fork**: abra https://github.com/luan-tavares/unifaat-es-2026 e clique em **Fork**.
3. **Clone do seu fork** (não o do professor) e cadastro do `upstream`:

   ```bash
   # troque SEU-USUARIO pelo seu usuario do GitHub
   git clone git@github.com:SEU-USUARIO/unifaat-es-2026.git
   cd unifaat-es-2026

   # cadastra o repositorio do professor com o apelido upstream (so para ler)
   git remote add upstream git@github.com:luan-tavares/unifaat-es-2026.git

   # confere: origin = seu fork, upstream = professor
   git remote -v
   ```

### 2. Dar `pull` para trazer a aula 15 e criar a sua branch

O `modelo-tf-15.md` foi publicado depois da aula: **ele só chega na sua máquina com o `pull`**.

```bash
# vai para o main (a copia do professor)
git switch main

# PULL: traz as aulas novas do professor, incluindo o modelo do TF 15
git pull --ff-only upstream main

# cria a branch do TF, com o seu RA, e entra nela
git switch -c 6325000-tf-15
```

Se o `git switch` reclamar de alterações, você esqueceu algo na branch anterior: faça o
commit lá, volte ao `main` e tente de novo. Se o `pull` reclamar, avise o professor: não
force nada.

### 3. Criar o diretório do TF e o arquivo de resposta a partir do modelo

O modelo com as **20 objetivas e as 7 dissertativas** está em `aula-15-revisao/modelo-tf-15.md`.
Crie o **diretório do seu TF** na raiz do repositório e copie o modelo para dentro dele, já com o
nome no padrão:

```bash
# cria o diretorio do seu TF na raiz do repositorio
mkdir tf15-6325000-maria-da-silva

# copia o modelo (as perguntas) para dentro dele, com o nome do seu arquivo de resposta
cp aula-15-revisao/modelo-tf-15.md tf15-6325000-maria-da-silva/tf15-6325000-maria-da-silva.md
```

A estrutura final fica assim:

```text
unifaat-es-2026/
├── aula-15-revisao/
└── tf15-6325000-maria-da-silva/
    └── tf15-6325000-maria-da-silva.md
```

Abra o arquivo no VS Code (`code tf15-6325000-maria-da-silva/tf15-6325000-maria-da-silva.md`),
preencha **Nome, RA e GitHub** no topo e responda cada questão no campo **Sua resposta:**. Nas
objetivas, escreva só a **letra** (de A a E). Nas dissertativas, escreva em **texto corrido, com as
suas palavras**. Não altere os enunciados.

### 4. Commitar e enviar para o seu fork

```bash
# confira que voce esta na sua branch (o * marca a atual), e nao no main
git branch

# confira que o .md aparece na lista (verde = vai no commit)
git status

# marca tudo e grava o commit
git add -A
git commit -m "TF-15"

# envia a branch para o SEU fork (origin), nunca para o upstream
git push -u origin 6325000-tf-15
```

### 5. Abrir o Pull Request (no site do GitHub)

O PR **não é um comando do Git**: ele é aberto no **site do GitHub**.

1. Abra o **seu fork** no navegador. Aparece o aviso **Compare & pull request**: clique nele.
   Se não aparecer, abra o link (troque `SEU-USUARIO` e o RA):
   `https://github.com/luan-tavares/unifaat-es-2026/compare/main...SEU-USUARIO:6325000-tf-15?expand=1`
2. Confira os dois lados:
   - **base repository:** `luan-tavares/unifaat-es-2026`, branch `main` (o do professor);
   - **head repository:** o seu fork, branch `RA-tf-15`.
3. **Título:** `TF-15 · RA · Nome` (ex.: `TF-15 · 6325000 · Maria da Silva`).
4. **Descrição:** cole o modelo abaixo e preencha.
5. Clique em **Create pull request**.

#### Modelo da descrição do PR

```text
TF 15 · Revisão (simulado)

Nome: Maria da Silva
RA: 6325000
GitHub: https://github.com/maria-silva

Diretório: tf15-6325000-maria-da-silva/
Arquivo: tf15-6325000-maria-da-silva.md
Objetivas respondidas: 20 de 20
Dissertativas respondidas: 7 de 7
```

## Entrega

- **Prazo:** a definir (o professor informa em aula).
- **O TF só é válido se o Pull Request aparecer** na lista de Pull requests do repositório do
  professor: https://github.com/luan-tavares/unifaat-es-2026/pulls
  Fazer o `push` sem abrir o PR **não é entrega**. Depois de abrir, confira que o seu PR
  aparece nessa lista.
- **Nunca commitar no `main`:** ele é cópia do professor e só recebe `pull`.
- O PR **não é mesclado**: o professor lê, corrige e fecha.
- Esqueceu algo depois de abrir o PR? Faça outro commit **na mesma branch** e dê `git push`:
  o PR se atualiza sozinho. Não abra outro.
- Respostas copiadas de colega, ou explicações de IA sem revisão, valem zero: o simulado é o
  **seu treino** para a prova no papel.
- **Depois de entregar**, treine no **simulado interativo** (botão `simulado →` da Aula 15 na
  timeline do site da disciplina), que corrige as objetivas na hora e mostra a resposta-modelo das
  dissertativas.
