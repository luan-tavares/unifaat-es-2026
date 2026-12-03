# TF 14 · Linux Básico

Nome: (seu nome completo)
RA: (seu RA)
GitHub: (link do seu perfil, ex.: https://github.com/maria-silva)

> Rode tudo no **terminal do WSL (Ubuntu)**, no seu computador. Em cada item, cole o **comando** e a
> **saída** num bloco de código, **tire o print** (com o seu usuário e o prompt visíveis) e salve com o nome
> indicado **neste diretório**, e escreva a explicação em texto corrido, com as suas palavras. Apague
> as linhas entre parênteses ao responder. Não cole conteúdo de chaves SSH nem senhas.

---

## Parte 1 · Diário de terminal

Rode cada comando, cole a saída e explique o que ela mostra.

### 1.1 · `uname -a`

```text
(Linux DESKTOP-IGA337A 6.18.58.1-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Tue Oct 27 00:24:11 UTC 2026 x86_64 GNU/Linux)
```

![print do uname -a](p1-1-uname.png)!

**Explicação:** 
Kernel em uso: 6.18.58.1-microsoft-standard-WSL2 e Nome da máquina (hostname): DESKTOP-IGA337A

### 1.2 · `id`

```text
(uid=1000(andre) gid=1000(andre) groups=1000(andre),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users))
```

![print do id](p1-2-id.png)!

**Explicação:** 
O usuário atual é andre, identificado por uid=1000(andre). O usuário andre pertence aos seguintes grupos:
- andre (grupo principal)
- adm
- cdrom
- sudo
- dip
- plugdev
- users

### 1.3 · `which git curl unzip`

```text
(/usr/bin/git
 /usr/bin/curl)
```

![print do which git curl unzip](p1-3-which.png)!

**Explicação:** 
Os resultados indicam que os dois programas estão instalados nos seguintes diretórios:
1. Git
- Caminho: /usr/bin/git
- Diretório: /usr/bin
2. Curl
- Caminho: /usr/bin/curl
- Diretório: /usr/bin
 Se caso algum não aparecer significa que o programa provavelmente não está instalado ou não está disponível na variável de ambiente PATH.
 Como instalar no Ubuntu (WSL2): 
 - Atualize a lista de pacotes: sudo apt update
 - Instale o Git: sudo apt install git -y
 - Instale o Curl: sudo apt install curl -y
 Como verificar novamente:
 which git
 which curl


### 1.4 · `echo $PATH`

```text
(/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/usr/lib/wsl/lib:/mnt/c/Program Files/WindowsApps/MicrosoftCorporationII.WindowsSubsystemForLinux_3.0.5.0_x64__8wekyb3d8bbwe:/mnt/c/Windows/system32:/mnt/c/Windows:/mnt/c/Windows/System32/Wbem:/mnt/c/Windows/System32/WindowsPowerShell/v1.0/:/mnt/c/Windows/System32/OpenSSH/:/mnt/c/Program Files/Git/cmd:/mnt/c/Program Files/WSL/:/mnt/c/Users/SONY/AppData/Local/Programs/Python/Launcher/:/mnt/c/Users/SONY/AppData/Local/Microsoft/WindowsApps:/mnt/c/Users/SONY/AppData/Local/Programs/Microsoft VS Code/bin:/snap/bin)
```

![print do echo $PATH](p1-4-path.png)!

**Explicação:** 
Existem 22 diretórios no total.
O primeiro diretório é: /usr/local/sbin
A ordem importa porque o Linux procura os programas seguindo a sequência dos diretórios definidos no PATH. Quando você executa um comando, o sistema procura o executável no primeiro diretório e continua procurando nos seguintes até encontrá-lo.

### 1.5 · `ls -la ~`

```text
(total 24
drwxrwxrwx 1 andre andre   512 Dec  1 00:44 .
drwxrwxrwx 1 andre andre   512 Nov 11 20:55 ..
drwxrwxrwx 1 andre andre   512 Dec  2 19:05 .git
-rwxrwxrwx 1 andre andre   219 Nov 11 20:55 .gitignore
-rwxrwxrwx 1 andre andre  3091 Nov 11 20:55 README.md
drwxrwxrwx 1 andre andre   512 Dec  1 00:44 assets
drwxrwxrwx 1 andre andre   512 Nov 11 20:55 aula-01-so-terminal
drwxrwxrwx 1 andre andre   512 Nov 11 20:55 aula-02-wsl-virtualizacao
drwxrwxrwx 1 andre andre   512 Nov 11 20:55 aula-03-linguagem-de-maquina
drwxrwxrwx 1 andre andre   512 Nov 11 20:55 aula-04-versionamento-git
drwxrwxrwx 1 andre andre   512 Nov 11 20:55 aula-05-git-github
drwxrwxrwx 1 andre andre   512 Nov 11 20:55 aula-06-revisao
drwxrwxrwx 1 andre andre   512 Nov 11 20:55 aula-07-python
drwxrwxrwx 1 andre andre   512 Nov 11 20:55 aula-08-oop
drwxrwxrwx 1 andre andre   512 Nov 11 20:55 aula-09-pilares
drwxrwxrwx 1 andre andre   512 Nov 11 20:55 aula-10-estrutura-de-dados
drwxrwxrwx 1 andre andre   512 Nov 11 20:55 aula-11-object-calisthenics
drwxrwxrwx 1 andre andre   512 Nov 11 21:43 aula-12-branches-fork-pr
drwxrwxrwx 1 andre andre   512 Nov 24 19:17 aula-13-arquitetura-de-software
drwxrwxrwx 1 andre andre   512 Dec  2 21:14 aula-14-linux-basico
drwxrwxrwx 1 andre andre   512 Nov 11 20:55 git-fluxo
-rwxrwxrwx 1 andre andre 19540 Dec  1 00:44 index.html
drwxrwxrwx 1 andre andre   512 Nov 11 20:55 src)
```

![print do ls -la ~](p1-5-ls.png)!

**Explicação:** 
Dois dot files/dot folders:
- .git: armazena o histórico, commits e branches do repositório Git.
- .gitignore: define quais arquivos e pastas o Git deve ignorar.
Permissões do arquivo .gitignore:
Permissão: -rwxrwxrwx
- Dono (andre): leitura (r), escrita (w) e execução (x).
- Grupo (andre): leitura (r), escrita (w) e execução (x).
- Outros: leitura (r), escrita (w) e execução (x).
O símbolo - indica que é um arquivo comum.

### 1.6 · `apt-cache depends git`

```text
(git
  Depends: libc6
  Depends: libcurl3t64-gnutls
  Depends: libexpat1
  Depends: libpcre2-8-0
  Depends: zlib1g
  Depends: perl
  Depends: liberror-perl
  Depends: git-man
  Depends: git-man
  Breaks: bash-completion
  Breaks: <cogito>
  Breaks: dgit
  Breaks: git-buildpackage
  Breaks: <git-el>
  Breaks: <gitosis>
  Breaks: gitpkg
  Breaks: guilt
  Breaks: openssh-client
  Breaks: stgit
  Breaks: stgit-contrib
  Recommends: ca-certificates
  Recommends: patch
  Recommends: less
  Recommends: <ssh-client>
    openssh-client
  Suggests: gettext-base
  Suggests: git-doc
  Suggests: git-email
  Suggests: git-gui
  Suggests: gitk
  Suggests: gitweb
  Suggests: git-cvs
  Suggests: git-svn)
```

![print do apt-cache depends git](p1-6-apt-depends.png)!

**Explicação:** 
Três dependências do Git e suas funções:
- libc6: biblioteca essencial do sistema Linux, necessária para executar programas.
- libcurl3t64-gnutls: biblioteca utilizada para transferências de dados pela internet, como comunicação com servidores remotos.
- zlib1g: biblioteca responsável pela compactação e descompactação de dados.
Por que o gerenciador de pacotes traz todas de uma vez?
Porque o Git depende dessas bibliotecas e ferramentas para funcionar corretamente. O gerenciador de pacotes identifica e instala automaticamente todas as dependências necessárias, garantindo o funcionamento do programa.

---

## Parte 2 · Permissões na prática

Rode os comandos na ordem e cole a saída de cada `ls -l` e de cada execução.

```bash
mkdir -p ~/tf14 && cd ~/tf14
echo 'echo "deploy ok"' > deploy.sh
ls -l deploy.sh
./deploy.sh
chmod u+x deploy.sh
ls -l deploy.sh
./deploy.sh
chmod 644 deploy.sh
ls -l deploy.sh
chmod 755 deploy.sh
ls -l deploy.sh
chmod 600 deploy.sh
ls -l deploy.sh
```

**Saídas:**

```text
(total 4
-rw-r--r-- 1 andre andre 17 Dec  2 21:33 deploy.sh)
```

![print das permissões](p2-permissoes.png)!

**Explicação:** 
Por que o primeiro ./deploy.sh deu Permission denied?
Porque o arquivo não tinha permissão de execução (x), impedindo que fosse executado diretamente.

O que o chmod u+x mudou?
Adicionou a permissão de execução (x) para o dono do arquivo. O ls -l passou de:
-rw-r--r-- para -rwxr--r--.

Permissões 644, 755 e 600:
- 644 (rw-r--r--): dono pode ler e escrever; grupo e outros podem apenas ler. Usada em arquivos comuns.
- 755 (rwxr-xr-x): dono pode ler, escrever e executar; grupo e outros podem ler e executar. Usada em scripts e diretórios públicos.
- 600 (rw-------): somente o dono pode ler e escrever. Usada em arquivos privados e sensíveis.

Por que a chave SSH privada exige 600?
Porque contém informações confidenciais de autenticação. A permissão 600 impede que outros usuários leiam ou modifiquem a chave, protegendo o acesso remoto.

---

## Parte 3 · Gerenciador de pacotes (apt)

Rode os comandos na ordem e cole a saída de cada um (se a saída for muito longa, cole só as
**10 primeiras linhas** e escreva `(...)`).

```bash
sudo apt update && sudo apt upgrade -y
apt show tree
apt-cache depends tree
sudo apt install tree -y
which tree
tree --version
sudo apt remove tree -y
which tree
```

**Saídas:**

```text
[sudo: authenticate] Password:
Hit:1 http://archive.ubuntu.com/ubuntu resolute InRelease
Get:2 http://archive.ubuntu.com/ubuntu resolute-updates InRelease [137 kB]
Get:3 http://security.ubuntu.com/ubuntu resolute-security InRelease [137 kB]
Get:4 http://archive.ubuntu.com/ubuntu resolute-backports InRelease [137 kB]
Get:5 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 Packages [935 kB]
Get:6 http://archive.ubuntu.com/ubuntu resolute-updates/main Translation-en [208 kB]
Get:7 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 Components [110 kB]
Get:8 http://archive.ubuntu.com/ubuntu resolute-updates/universe amd64 Packages [433 kB]
Get:9 http://security.ubuntu.com/ubuntu resolute-security/main amd64 Packages [771 kB]
Get:10 http://archive.ubuntu.com/ubuntu resolute-updates/universe Translation-en [140 kB]...
```

![print do apt](p3-apt.png)!

**Explicação:** 
Diferença entre apt update e apt upgrade:
- apt update: atualiza a lista de pacotes disponíveis nos repositórios.
- apt upgrade: atualiza os programas instalados para suas versões mais recentes.
A ordem importa porque primeiro é necessário atualizar a lista de pacotes para depois instalar as atualizações disponíveis.

Do que o tree depende?
O comando apt-cache depends tree mostra as bibliotecas e os pacotes necessários para o funcionamento do tree, como libc6.

Em que diretório o binário foi instalado?
Normalmente em /usr/bin/tree, dentro do diretório /usr/bin.

O que mudou no segundo which tree, depois do remove?
Antes, o comando mostrava /usr/bin/tree. Depois da remoção, não encontrou mais o executável, indicando que o programa foi desinstalado.
