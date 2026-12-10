# TF 14 · Linux Básico

Nome: Icaro Ferrari de Senço
RA: 1926102
GitHub: https://github.com/IcaroSenco

---

## Parte 1 · Diário de terminal

### 1.1 · `uname -a`

```text
$ uname -a
Linux DESKTOP-JH940N9 6.18.33.2-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Thu Jun 18 21:54:43 UTC 2026 x86_64 GNU/Linux
```

![print do uname -a](p1-1-uname.png)

**Explicação:** O kernel em uso é o 6.18.33.2-microsoft-standard-WSL2. O "microsoft-standard-WSL2" no nome mostra que é o kernel Linux que a Microsoft compila para o WSL 2: o Ubuntu roda numa máquina virtual leve, com um kernel Linux de verdade, e não em cima do kernel do Windows. O nome da máquina é **DESKTOP-JH940N9**, que o WSL herda do nome do computador no Windows, e a arquitetura é x86_64.

### 1.2 · `id`

```text
$ id
uid=1000(icarodesenco) gid=1000(icarodesenco) groups=1000(icarodesenco),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users)
```

![print do id](p1-2-id.png)

**Explicação:** O meu usuário é **icarodesenco**, com uid 1000 (o número que o Linux usa de verdade para identificar o usuário; o primeiro usuário criado costuma receber 1000). Os meus grupos são: icarodesenco, adm, cdrom, sudo, dip, plugdev, users. Estou no grupo **sudo**, e é ele que me deixa rodar um comando como administrador (root) colocando sudo na frente e digitando a minha senha, como no apt install. Sem esse grupo, o Linux recusaria qualquer comando que mexe no sistema.

### 1.3 · `which git curl unzip`

```text
$ which git curl unzip
/usr/bin/git
/usr/bin/curl
```

![print do which git curl unzip](p1-3-which.png)

**Explicação:** O **git** está em /usr/bin/git. O **curl** está em /usr/bin/curl. O **unzip** não apareceu: o which não achou esse binário em nenhum diretório do PATH, ou seja, ele não está instalado. Para instalar: sudo apt install unzip. Os binários instalados pelo apt ficam em /usr/bin, que é onde o sistema guarda os programas dos pacotes.

### 1.4 · `echo $PATH`

```text
$ echo $PATH
/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/usr/lib/wsl/lib:/mnt/c/Program Files/Common Files/Oracle/Java/javapath:/mnt/c/WINDOWS/system32:/mnt/c/WINDOWS:/mnt/c/WINDOWS/System32/Wbem:/mnt/c/WINDOWS/System32/WindowsPowerShell/v1.0/:/mnt/c/WINDOWS/System32/OpenSSH/:/mnt/c/Program Files/NVIDIA Corporation/NVIDIA App/NvDLISR:/mnt/c/Program Files (x86)/NVIDIA Corporation/PhysX/Common:/mnt/c/Program Files (x86)/Microsoft VS Code/bin:/mnt/c/Program Files/dotnet/:/mnt/c/Program Files (x86)/Windows Kits/10/Windows Performance Toolkit/:/mnt/c/Program Files/Common Files/Autodesk Shared/:/mnt/c/Program Files/Microsoft SQL Server/150/Tools/Binn/:/mnt/c/ProgramData/UNIVALI/Portugol Studio:/mnt/c/Program Files/Git/cmd:/mnt/c/Users/MACHA/AppData/Local/Programs/Python/Python314/Scripts/:/mnt/c/Users/MACHA/AppData/Local/Programs/Python/Python314/:/mnt/c/Users/MACHA/AppData/Local/Microsoft/WindowsApps:/mnt/c/Users/MACHA/AppData/Local/Programs/Microsoft VS Code/bin:/mnt/c/Users/MACHA/AppData/Local/GitHubDesktop/bin:/mnt/c/Users/MACHA/AppData/Local/Programs/Kiro/bin:/mnt/c/Users/MACHA/.local/bin:/snap/bin
```

![print do echo $PATH](p1-4-path.png)

**Explicação:** O PATH tem 32 diretórios, separados por dois-pontos, e o primeiro é /usr/local/sbin. Quando eu digito um comando, o shell procura o binário nesses diretórios da esquerda para a direita e roda o primeiro que achar; por isso a ordem importa: se existirem dois programas com o mesmo nome, ganha o que está no diretório que vem antes. Dos 32, 22 começam com /mnt/: são pastas do Windows que o WSL acrescenta no fim, e é por isso que dá para chamar o explorer.exe e o code de dentro do Ubuntu.

### 1.5 · `ls -la ~`

```text
$ ls -la ~
total 56
drwxr-x---  7 icarodesenco icarodesenco 4096 Dec  9 23:07 .
drwxr-xr-x  3 root         root         4096 Aug 26 19:37 ..
-rw-------  1 icarodesenco icarodesenco 3053 Oct 20 21:02 .bash_history
-rw-r--r--  1 icarodesenco icarodesenco  220 Aug 26 19:37 .bash_logout
-rw-r--r--  1 icarodesenco icarodesenco 3771 Aug 26 19:37 .bashrc
drwxr-x---  4 icarodesenco icarodesenco 4096 Aug 26 19:38 .cache
drwxr-x---  3 icarodesenco icarodesenco 4096 Aug 26 19:38 .config
-rw-------  1 icarodesenco icarodesenco   73 Sep 29 21:20 .git-credentials
-rw-r--r--  1 icarodesenco icarodesenco   88 Sep 15 20:29 .gitconfig
-rw-------  1 icarodesenco icarodesenco   20 Sep 15 19:54 .lesshst
-rw-rw-r--  1 icarodesenco icarodesenco    0 Dec  9 23:03 .motd_shown
-rw-r--r--  1 icarodesenco icarodesenco  807 Aug 26 19:37 .profile
drwx------  2 icarodesenco icarodesenco 4096 Dec  9 23:07 .ssh
drwxr-xr-x  3 icarodesenco icarodesenco 4096 Dec  9 23:03 TFs-ES
drwxr-xr-x 22 icarodesenco icarodesenco 4096 Dec  9 23:20 unifaat-es-2026
```

![print do ls -la ~](p1-5-ls.png)

**Explicação:** Dois dot files da minha home (o ponto na frente do nome é o que os deixa ocultos no ls sem o -a):

- **.bashrc**: script que o bash executa toda vez que eu abro um terminal; é onde ficam os aliases, as cores do prompt e as variáveis que eu quero sempre carregadas.
- **.profile**: lido no login; é ele que, por exemplo, acrescenta ~/.local/bin ao PATH e chama o .bashrc.

Lendo as permissões do **.bashrc** (-rw-r--r--): o primeiro caractere (-) diz que é um arquivo comum; depois vêm três trios. rw- é do dono (icarodesenco), que lê, escreve e não executa; r-- é do grupo (icarodesenco), que lê, não escreve e não executa; e r-- é de todos os outros usuários, que lê, não escreve e não executa.

### 1.6 · `apt-cache depends git`

```text
$ apt-cache depends git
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
  Suggests: git-svn
```

![print do apt-cache depends git](p1-6-apt-depends.png)

**Explicação:** Três dependências do git:

- **libcurl3t64-gnutls**: biblioteca de transferência por HTTP/HTTPS; é o que o Git usa para clonar e dar push em repositórios por https.
- **zlib1g**: biblioteca de compressão; o Git guarda cada objeto (commit, arquivo, árvore) comprimido com ela dentro da pasta .git.
- **perl**: a linguagem Perl, usada por vários comandos auxiliares do Git que são scripts, como partes do git add -p e do git send-email.

O gerenciador de pacotes traz todas de uma vez porque o git não funciona sem elas: o apt lê essa lista de dependências no catálogo, descobre quais ainda não estão instaladas e instala tudo na ordem certa. Sem ele, eu teria que descobrir e instalar cada biblioteca na mão, na versão compatível.

---

## Parte 2 · Permissões na prática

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
$ ls -l deploy.sh
-rw-r--r-- 1 icarodesenco icarodesenco 17 Dec  9 23:36 deploy.sh
$ ./deploy.sh
-bash: ./deploy.sh: Permission denied
$ chmod u+x deploy.sh
$ ls -l deploy.sh
-rwxr--r-- 1 icarodesenco icarodesenco 17 Dec  9 23:36 deploy.sh
$ ./deploy.sh
deploy ok
$ chmod 644 deploy.sh
$ ls -l deploy.sh
-rw-r--r-- 1 icarodesenco icarodesenco 17 Dec  9 23:36 deploy.sh
$ chmod 755 deploy.sh
$ ls -l deploy.sh
-rwxr-xr-x 1 icarodesenco icarodesenco 17 Dec  9 23:36 deploy.sh
$ chmod 600 deploy.sh
$ ls -l deploy.sh
-rw------- 1 icarodesenco icarodesenco 17 Dec  9 23:36 deploy.sh
```

![print das permissões](p2-permissoes.png)

**Explicação:**

1. O primeiro ./deploy.sh deu Permission denied porque o arquivo foi criado pelo echo com 644 (-rw-r--r--): ninguém tinha o x de execução. Para rodar um arquivo direto com ./, o Linux exige a permissão de execução, não basta poder ler.
2. O chmod u+x acrescentou o x só para o dono (u = user): o ls -l passou de -rw-r--r-- para -rwxr--r--, e o ./deploy.sh imprimiu "deploy ok".
3. Cada dígito é a soma de r = 4, w = 2 e x = 1, na ordem dono, grupo e outros. **644** = rw- r-- r--: o dono lê e escreve, o grupo e os outros só leem; é o padrão de arquivos comuns, como um texto ou um .py que ninguém mais deve editar. **755** = rwx r-x r-x: o dono faz tudo e os outros leem e executam; é o padrão de scripts e de diretórios (num diretório, o x é o que deixa entrar nele). **600** = rw- --- ---: só o dono lê e escreve, e mais ninguém nem lê; é para arquivos secretos, como senhas e chaves.
4. A chave SSH privada exige 600 porque ela é a minha identidade no GitHub: se outro usuário da máquina pudesse lê-la, poderia se passar por mim. O próprio SSH confere isso e recusa usar uma chave com permissão aberta demais (UNPROTECTED PRIVATE KEY FILE).

---

## Parte 3 · Gerenciador de pacotes (apt)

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
Setting up git (1:2.53.0-1ubuntu1.2) ...
Setting up curl (8.18.0-1ubuntu2.8) ...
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
  Upgrading: 0, Installing: 1, Removing: 0, Not Upgrading: 0
  Download size: 53.5 kB
  Space needed: 125 kB / 1024 GB available

Get:1 http://archive.ubuntu.com/ubuntu resolute/universe amd64 tree amd64 2.3.1-1 [53.5 kB]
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
  Upgrading: 0, Installing: 0, Removing: 1, Not Upgrading: 0
  Freed space: 125 kB

Removing tree (2.3.1-1) ...

$ which tree
(sem saida: o tree foi removido)
```

![print do apt](p3-apt.png)

![print do apt, continuacao](p3-apt-2.png)

**Explicação:**

1. O apt update só atualiza o catálogo: baixa dos repositórios a lista de pacotes e versões disponíveis, sem instalar nada. O apt upgrade é que instala as versões novas dos programas que já estão na máquina, comparando com esse catálogo. A ordem importa porque, sem o update antes, o upgrade compara com uma lista velha e não enxerga as atualizações novas.
2. Segundo o apt-cache depends, o tree depende só da **libc6**, a biblioteca padrão do C que praticamente todo programa do Linux usa, e que já estava instalada; por isso o apt instalou só o próprio tree.
3. O binário foi instalado em **/usr/bin/tree**, o diretório dos programas que vêm dos pacotes, e que já está no PATH; por isso dá para digitar só tree.
4. Depois do apt remove, o segundo which tree não imprimiu nada (e terminou com erro), porque o binário foi apagado de /usr/bin e o shell não acha mais nenhum tree em nenhum diretório do PATH.
