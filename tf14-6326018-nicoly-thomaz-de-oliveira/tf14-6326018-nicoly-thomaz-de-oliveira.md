# TF 14 · Linux Básico

Nome: Nicoly Thomaz de Oliveira
RA: 6326018
GitHub: https://github.com/NicolyThomaz

> Rode tudo no **terminal do WSL (Ubuntu)**, no seu computador. Em cada item, cole o **comando** e a
> **saída** num bloco de código, **tire o print** (com o seu usuário e o prompt visíveis) e salve com o nome
> indicado **neste diretório**, e escreva a explicação em texto corrido, com as suas palavras. Apague
> as linhas entre parênteses ao responder. Não cole conteúdo de chaves SSH nem senhas.

---

## Parte 1 · Diário de terminal

Rode cada comando, cole a saída e explique o que ela mostra.

### 1.1 · `uname -a`

```text
Linux DESKTOP-EQ87KF1 6.18.33.2-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Thu Jun 18 21:54:43 UTC 2026 x86_64 GNU/Linux
```

![print do uname -a](p1-1-uname.png)

**Explicação:** O kernel utilizado é o Linux 6.18.33.2-microsoft-standard-WSL2. O nome da máquina é DESKTOP-EQ87KF1.

### 1.2 · `id`

```text
uid=1000(nicoly) gid=1000(nicoly) groups=1000(nicoly),4(adm),20(dialout),24(cdrom),25(floppy),27(sudo),29(audio),30(dip),44(video),46(plugdev),100(users),105(netdev)
```

![print do id](p1-2-id.png)

**Explicação:** O usuário é nicoly, pertence ao grupo principal nicoly e aos grupos adm, dialout, cdrom, floppy, sudo, audio, dip, video, plugdev, users e netdev. O sudo permite executar comandos com privilégios de administrador.

### 1.3 · `which git curl unzip`

```text
/usr/bin/git
/usr/bin/curl
```

![print do which git curl unzip](p1-3-which.png)

**Explicação:** O git está no diretório /usr/bin/git e o curl em /usr/bin/url. Significa que o sistema não encontrou o executável no PATH, para instalar o unzip precisa executar sudo apt update e sudo apt install unzip.

### 1.4 · `echo $PATH`

```text
/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/usr/lib/wsl/lib:/mnt/c/Program Files/WindowsApps/MicrosoftCorporationII.WindowsSubsystemForLinux_2.7.12.0_x64__8wekyb3d8bbwe:/mnt/c/WINDOWS/system32:/mnt/c/WINDOWS:/mnt/c/WINDOWS/System32/Wbem:/mnt/c/WINDOWS/System32/WindowsPowerShell/v1.0/:/mnt/c/WINDOWS/System32/OpenSSH/:/mnt/c/ProgramData/UNIVALI/Portugol Studio:/mnt/c/Program Files/Git/cmd:/mnt/c/Users/nicol/AppData/Local/Microsoft/WindowsApps:/mnt/c/Users/nicol/AppData/Local/Programs/Microsoft VS Code/bin:/mnt/c/Users/nicol/AppData/Local/Python/bin:/mnt/c/Users/nicol/AppData/Local/Programs/Microsoft VS Code/bin/copilot-shim:/snap/bin
```

![print do echo $PATH](p1-4-path.png)

**Explicação:** 22 diretórios, o primeiro sendo o /usr/local/sbin. A ordem é importante porque, se existirem programas com o mesmo nome em locais diferentes, será executado o primeiro que for encontrado nos diretórios.

### 1.5 · `ls -la ~`

```text
total 64
drwxr-x--- 6 nicoly nicoly 4096 Nov 24 08:47 .
drwxr-xr-x 3 root   root   4096 Aug 29 22:25 ..
-rw------- 1 nicoly nicoly 8886 Nov 29 20:45 .bash_history
-rw-r--r-- 1 nicoly nicoly  220 Aug 29 22:25 .bash_logout
-rw-r--r-- 1 nicoly nicoly 3771 Aug 29 22:25 .bashrc
drwxr-x--- 8 nicoly nicoly 4096 Nov  3 16:12 .cache
drwxr-x--- 5 nicoly nicoly 4096 Nov  3 16:12 .config
-rw-r--r-- 1 nicoly nicoly   62 Sep 16 22:53 .gitconfig
-rw------- 1 nicoly nicoly   20 Nov 24 08:47 .lesshst
drwx------ 3 nicoly nicoly 4096 Sep 20 21:37 .local
-rw-r--r-- 1 nicoly nicoly    0 Nov 29 00:31 .motd_shown
-rw-r--r-- 1 nicoly nicoly  807 Aug 29 22:25 .profile
-rw-r--r-- 1 nicoly nicoly 4240 Nov  4 02:38 .python_history
drwx------ 2 nicoly nicoly 4096 Sep 16 22:43 .ssh
```

![print do ls -la ~](p1-5-ls.png)

**Explicação:** O .bashrc armazena as configurações do temrinal Bash, o .ssh guarda chaves e configurações de conexões SSH. O diretório .ssh tem permissão drwx------, o d indica que é um diretório, o rwx indica que o dono possui permissões de leitura, escrita e execução e --- indica que o grupo e os outros usuários não possuem nenhuma permissão.

### 1.6 · `apt-cache depends git`

```text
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

**Explicação:** libc6, libcurl3t64-gnutls e zlib1g são dependências do git, o primeiro fornece funções básicas que são utilizadas pelos programas, o segundo permite realizar transferências de dados pela rede por meio de protocolos como HTTP e HTTPS, o terceiro é usado para compactar e descompactar dados. São trazidas todas de uma vez para garantir que o programa tenha todos os recursos necessários para funcionar.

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
-rw-r--r-- 1 nicoly nicoly 17 Nov 29 21:37 deploy.sh
-bash: ./deploy.sh: Permission denied
-rwxr--r-- 1 nicoly nicoly 17 Nov 29 21:37 deploy.sh
deploy ok
-rw-r--r-- 1 nicoly nicoly 17 Nov 29 21:37 deploy.sh
-rwxr-xr-x 1 nicoly nicoly 17 Nov 29 21:37 deploy.sh
-rw------- 1 nicoly nicoly 17 Nov 29 21:37 deploy.sh
```

![print das permissões](p2-permissoes.png)

**Explicação:** 1 - O arquivo foi criado com permissão de ler, mas sem permissão de executar.

2 - Foi de rw-r--r-- para rwxr--r--, permitindo que o dono execute o arquivo além de ler e escrever.

3 - A permissão 644 é utilizada quando queremos que o arquivo possa ser lido e editado pelo dono, enquanto o grupo e os outros usuários podem apenas ler. Por isso, as permissões são representadas por rw-r--r--. Já a permissão 755 é usada quando é necessário permitir que o dono leia, edite e execute o arquivo, enquanto o grupo e os outros usuários podem apenas ler e executar. Suas permissões são representadas por rwxr-xr-x. A permissão 600 permite que apenas o dono leia e edite o arquivo, sem conceder permissões ao grupo e aos outros usuários.

4 - A chave SSH privada é um arquivo que não pode ser acessado por qualquer pessoa, pois seu uso indevido pode permitir o acesso a informações confidenciais. Por isso, a permissão 600 é a mais adequada, já que impede que o grupo e os outros usuários acessem o arquivo, deixando apenas o dono com permissões de leitura e escrita.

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
Hit:1 https://dl.google.com/linux/chrome-stable/deb stable InRelease
Hit:2 http://archive.ubuntu.com/ubuntu resolute InRelease
Hit:3 http://security.ubuntu.com/ubuntu resolute-security InRelease
Hit:4 http://archive.ubuntu.com/ubuntu resolute-updates InRelease
Hit:5 http://archive.ubuntu.com/ubuntu resolute-backports InRelease
All packages are up to date.
Get another security update through Ubuntu Pro with 'esm-apps' enabled:
  python3-pip-whl
Learn more about Ubuntu Pro at https://ubuntu.com/pro
Summary:
  Upgrading: 0, Installing: 0, Removing: 0, Not Upgrading: 0

Package: tree
Version: 2.3.1-1
Priority: optional
Section: universe/utils
Origin: Ubuntu
Maintainer: Ubuntu Developers <ubuntu-devel-discuss@lists.ubuntu.com>
Original-Maintainer: Florian Ernst <florian@debian.org>
Bugs: https://bugs.launchpad.net/ubuntu/+filebug
Installed-Size: 125 kB
Depends: libc6 (>= 2.38) (...)

tree
  Depends: libc6

Installing:
  tree

Summary:
  Upgrading: 0, Installing: 1, Removing: 0, Not Upgrading: 0
  Download size: 53.5 kB
  Space needed: 125 kB / 1024 GB available

Get:1 http://archive.ubuntu.com/ubuntu resolute/universe amd64 tree amd64 2.3.1-1 [53.5 kB]
Fetched 53.5 kB in 1s (45.1 kB/s)
Selecting previously unselected package tree.
(Reading database ... 41734 files and directories currently installed.) (...)

/usr/bin/tree

tree v2.3.1 © 1996 - 2026 by Steve Baker, Thomas Moore, Francesc Rocher, Florian Sesser, Kyosuke Tokoro

REMOVING:
  tree

Summary:
  Upgrading: 0, Installing: 0, Removing: 1, Not Upgrading: 0
  Freed space: 125 kB

(Reading database ... 41739 files and directories currently installed.)
Removing tree (2.3.1-1) ...
Processing triggers for man-db (2.13.1-1build1) ...
```

![print do apt](p3-apt.png)
![print do apt - segunda parte](p3-apt1.png)

**Explicação:** 1 - O apt update atualiza a lista de pacotes disponíveis, enquanto o apt upgrade instala as atualizações dos programas no sistema. A ordem importa porque primeiro é necessário atualizar a lista para identificar atualizações disponíveis, para depois instalar.

2 - O tree depende do libc6, que permite realizar funções básicas.

3 - No diretório /usr/bin/tree.

4 - Não teve saída, o executável foi removido e não estava disponível no PATH.
