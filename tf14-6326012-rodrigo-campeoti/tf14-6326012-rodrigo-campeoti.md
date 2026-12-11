# TF 14 · Linux Básico

Nome: Rodrigo Campeoti
RA: 6326012
GitHub: https://github.com/campeoti

> Rode tudo no **terminal do WSL (Ubuntu)**, no seu computador. Em cada item, cole o **comando** e a
> **saída** num bloco de código, **tire o print** (com o seu usuário e o prompt visíveis) e salve com o nome
> indicado **neste diretório**, e escreva a explicação em texto corrido, com as suas palavras. Apague
> as linhas entre parênteses ao responder. Não cole conteúdo de chaves SSH nem senhas.

---

## Parte 1 · Diário de terminal

Rode cada comando, cole a saída e explique o que ela mostra.

### 1.1 · `uname -a`

```text
rodrigo@RodrigoHP:~$ uname -a
Linux RodrigoHP 6.18.58.1-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Tue Oct 27 00:24:11 UTC 2026 x86_64 GNU/Linux
```

![print do uname -a](p1-1-uname.png)

**Explicação:** O kernel em uso e o Linux 6.18.58.1-microsoft-standard-WSL2, que e o kernel que a
Microsoft compila pro WSL 2, rodando em 64 bits (x86_64). O nome da maquina e RodrigoHP, o mesmo nome
do meu computador no Windows.

### 1.2 · `id`

```text
rodrigo@RodrigoHP:~$ id
uid=1000(rodrigo) gid=1000(rodrigo) groups=1000(rodrigo),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users)
```

![print do id](p1-2-id.png)

**Explicação:** O meu usuario e o rodrigo, com uid 1000 (o primeiro usuario comum criado na
maquina) e o grupo principal tambem rodrigo. Eu estou nos grupos rodrigo, adm, cdrom, sudo, dip,
plugdev e users. O grupo sudo e o que me deixa rodar comandos como administrador (root) usando o
sudo e a minha senha, como instalar programas com o apt.

### 1.3 · `which git curl unzip`

```text
rodrigo@RodrigoHP:~$ which git curl unzip
/usr/bin/git
/usr/bin/curl
```

![print do which git curl unzip](p1-3-which.png)

**Explicação:** O git e o curl estao no diretorio /usr/bin, que e onde ficam os binarios
instalados pelo gerenciador de pacotes. O unzip nao apareceu, o que significa que ele nao esta
instalado (o which nao achou nenhum binario com esse nome em nenhum diretorio do PATH). Pra
instalar e so rodar sudo apt install unzip.

### 1.4 · `echo $PATH`

```text
rodrigo@RodrigoHP:~$ echo $PATH
/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/usr/lib/wsl/lib:/mnt/c/Program Files/WindowsApps/MicrosoftCorporationII.WindowsSubsystemForLinux_3.0.5.0_x64__8wekyb3d8bbwe:/mnt/c/WINDOWS/system32:/mnt/c/WINDOWS:/mnt/c/WINDOWS/System32/Wbem:/mnt/c/WINDOWS/System32/WindowsPowerShell/v1.0/:/mnt/c/WINDOWS/System32/OpenSSH/:/mnt/c/Program Files/nodejs/:/mnt/c/Program Files/Git/cmd:/mnt/c/Program Files/WSL/:/mnt/c/Users/rodri/AppData/Local/Microsoft/WindowsApps:/mnt/c/Users/rodri/AppData/Local/Programs/Microsoft VS Code/bin:/mnt/c/Users/rodri/AppData/Local/Python/bin:/mnt/c/Users/rodri/AppData/Roaming/npm:/snap/bin
```

![print do echo $PATH](p1-4-path.png)

**Explicação:** O PATH tem 23 diretorios separados por dois pontos: os 9 primeiros sao do Linux, os
seguintes sao pastas do Windows montadas em /mnt/c (o WSL junta o PATH do Windows) e o ultimo e o
/snap/bin. O primeiro e o /usr/local/sbin. A ordem importa porque quando eu digito um comando o
terminal procura nos diretorios nessa ordem e roda o primeiro que achar, entao se tiver um git no
Linux e outro no Windows, o do Linux ganha porque vem antes.

### 1.5 · `ls -la ~`

```text
rodrigo@RodrigoHP:~$ ls -la ~
total 28
drwxr-x--- 4 rodrigo rodrigo 4096 Dec 11 02:45 .
drwxr-xr-x 3 root    root    4096 Dec 11 02:28 ..
-rw-r--r-- 1 rodrigo rodrigo  220 Dec 11 02:28 .bash_logout
-rw-r--r-- 1 rodrigo rodrigo 3771 Dec 11 02:28 .bashrc
drwx------ 4 rodrigo rodrigo 4096 Dec 11 02:45 .cache
drwxr-xr-x 3 rodrigo rodrigo 4096 Dec 11 02:45 .config
-rw-rw-r-- 1 rodrigo rodrigo    0 Dec 11 02:36 .motd_shown
-rw-r--r-- 1 rodrigo rodrigo  807 Dec 11 02:28 .profile
```

![print do ls -la ~](p1-5-ls.png)

**Explicação:** O .bashrc e o arquivo de configuracao do bash que roda toda vez que eu abro um
terminal, nele ficam os apelidos (alias), as cores e o formato do prompt. O .profile roda quando eu
faco login e e onde normalmente se acrescenta diretorio no PATH. Lendo as permissoes do .bashrc,
-rw-r--r--: o primeiro traco diz que e um arquivo comum; o dono (rodrigo) tem rw-, le e escreve;
o grupo (rodrigo) tem r--, so le; e os outros tem r--, tambem so leem. Ninguem executa.

### 1.6 · `apt-cache depends git`

```text
rodrigo@RodrigoHP:~$ apt-cache depends git
git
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
  Breaks: <dgit>
  Breaks: <git-buildpackage>
  Breaks: <git-el>
  Breaks: <gitosis>
  Breaks: <gitpkg>
  Breaks: <guilt>
  Breaks: openssh-client
  Breaks: <stgit>
  Breaks: <stgit-contrib>
  Recommends: ca-certificates
  Recommends: patch
  Recommends: less
  Recommends: <ssh-client>
    openssh-client
  Suggests: gettext-base
  Suggests: git-doc
  Suggests: <git-email>
  Suggests: <git-gui>
  Suggests: <gitk>
  Suggests: <gitweb>
  Suggests: <git-cvs>
  Suggests: <git-svn>
```

![print do apt-cache depends git](p1-6-apt-depends.png)

**Explicação:** Tres dependencias do git: a libcurl3t64-gnutls, que e a biblioteca que faz as
conexoes HTTP e HTTPS (usada no clone, push e pull por https); a zlib1g, que compacta e descompacta
os objetos que o git guarda dentro da pasta .git; e o perl, a linguagem em que alguns comandos do
git sao escritos. O gerenciador de pacotes traz todas de uma vez porque o git nao funciona sem
elas, e ele ja sabe quais sao e quais versoes combinam, entao eu nao preciso descobrir e instalar
uma por uma na mao.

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
-rw-r--r-- 1 rodrigo rodrigo 17 Dec 11 02:49 deploy.sh
bash: ./deploy.sh: Permission denied
-rwxr--r-- 1 rodrigo rodrigo 17 Dec 11 02:49 deploy.sh
deploy ok
-rw-r--r-- 1 rodrigo rodrigo 17 Dec 11 02:49 deploy.sh
-rwxr-xr-x 1 rodrigo rodrigo 17 Dec 11 02:49 deploy.sh
-rw------- 1 rodrigo rodrigo 17 Dec 11 02:49 deploy.sh
```

![print das permissões](p2-permissoes.png)

**Explicação:** (1) O primeiro ./deploy.sh deu Permission denied porque o arquivo foi criado com
rw-r--r-- (644), sem o x em ninguem, entao nem eu, que sou o dono, podia executar. (2) O chmod u+x
deu o x so pro dono: o ls -l passou de -rw-r--r-- pra -rwxr--r--, e ai o script rodou e mostrou
deploy ok. (3) O 644 (rw-r--r--) deixa o dono ler e escrever e o grupo e os outros so lerem, e e o
usado em arquivo comum, como texto e configuracao. O 755 (rwxr-xr-x) deixa o dono fazer tudo e o
grupo e os outros lerem e executarem, e e o usado em script, programa e diretorio. O 600 (rw-------)
deixa so o dono ler e escrever e mais ninguem faz nada, e e o usado em arquivo secreto. (4) A chave
SSH privada exige 600 porque quem tem ela consegue entrar como eu no GitHub ou num servidor, entao
so eu posso ler; se ela estiver aberta pra outros o proprio ssh recusa usar.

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
$ sudo apt update && sudo apt upgrade -y
(...)
Setting up libpam-systemd:amd64 (259.9-0ubuntu0.1) ...
Setting up curl (8.18.0-1ubuntu2.8) ...
Setting up polkitd (127-2ubuntu1.1) ...
Setting up snapd (2.78+ubuntu26.04) ...
(...)
Processing triggers for man-db (2.13.1-1build1) ...
Processing triggers for libselinux1:amd64 (3.9-4build1) ...

$ apt show tree
Package: tree
Version: 2.3.1-1
Priority: optional
Section: universe/utils
Origin: Ubuntu
Maintainer: Ubuntu Developers <ubuntu-devel-discuss@lists.ubuntu.com>
Original-Maintainer: Florian Ernst <florian@debian.org>
Bugs: https://bugs.launchpad.net/ubuntu/+filebug
Installed-Size: 125 kB
Depends: libc6 (>= 2.38)
(...)

$ apt-cache depends tree
tree
  Depends: libc6

$ sudo apt install tree -y
Installing:
  tree

Summary:
  Upgrading: 0, Installing: 1, Removing: 0, Not Upgrading: 2
  Download size: 53.5 kB
  Space needed: 125 kB / 1024 GB available

Get:1 http://archive.ubuntu.com/ubuntu resolute/universe amd64 tree amd64 2.3.1-1 [53.5 kB]
Fetched 53.5 kB in 1s (67.1 kB/s)
Selecting previously unselected package tree.
(...)
Setting up tree (2.3.1-1) ...

$ which tree
/usr/bin/tree

$ tree --version
tree v2.3.1 © 1996 - 2026 by Steve Baker, Thomas Moore, Francesc Rocher, Florian Sesser, Kyosuke Tokoro

$ sudo apt remove tree -y
REMOVING:
  tree

Summary:
  Upgrading: 0, Installing: 0, Removing: 1, Not Upgrading: 2
  Freed space: 125 kB

(Reading database ... 36010 files and directories currently installed.)
Removing tree (2.3.1-1) ...
Processing triggers for man-db (2.13.1-1build1) ...

$ which tree
```

![print do apt](p3-apt.png)

![print do apt (show)](p3-apt-2.png)

![print do apt (install e remove)](p3-apt-3.png)

**Explicação:** (1) O apt update so baixa a lista atualizada dos pacotes e das versoes que existem
nos repositorios, sem mudar nenhum programa, e o apt upgrade usa essa lista pra instalar as versoes
novas do que ja esta instalado. A ordem importa porque sem o update o upgrade compara com uma lista
velha e nao enxerga as versoes novas. (2) Segundo o apt-cache depends, o tree depende so da libc6,
a biblioteca padrao do C que quase todo programa usa (o apt show diz que precisa da versao 2.38 ou
maior). (3) O binario foi instalado em /usr/bin/tree. (4) No segundo which tree nao apareceu nada,
porque depois do remove o binario foi apagado do /usr/bin e nao existe mais em nenhum diretorio do
PATH.
