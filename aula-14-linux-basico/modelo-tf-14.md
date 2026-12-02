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
Linux DESKTOP-CBBCMPK 6.18.33.2-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Thu Jun 18 21:54:43 UTC 2026 x86_64 GNU/LinuxLinux DESKTOP-CBBCMPK 6.18.33.2-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Thu Jun 18 21:54:43 UTC 2026 x86_64 GNU/Linux
```

![print do uname -a](![alt text](p1-1-uname.png))

**Explicação:** (O kernel é Linux e o nome da máquina é "DESKTOP-CBBCMPK")

### 1.2 · `id`

```text
uid=1000(akami) gid=1000(akami) groups=1000(akami),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users)
```

![print do id](![alt text](p1-2-id.png))

**Explicação:** (Usuário akami e está nos grupos akami, adm, cdrom, sudo, dip, plugdev e users. E o grupo sudo permite que o usuário execute comandos com privilégios de superusuário (root/administrador) usando o comando)

### 1.3 · `which git curl unzip`

```text
(/usr/bin/git
/usr/bin/curl)
```

![print do which git curl unzip](![alt text](p1-3-which.png))

**Explicação:** (Os binários git e curl estão no diretório /usr/bin (/usr/bin/git e /usr/bin/curl. O comando unzip não apareceu porque ele não está instalado no sistema e é possível se instalar usando o comando: sudo apt update && sudo apt install unzip -y)

### 1.4 · `echo $PATH`

```text
(/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/usr/lib/wsl/lib:/mnt/c/Program Files/WindowsApps/MicrosoftCorporationII.WindowsSubsystemForLinux_2.7.12.0_x64__8wekyb3d8bbwe:/mnt/c/Program Files (x86)/Common Files/Oracle/Java/javapath:/mnt/c/WINDOWS/system32:/mnt/c/WINDOWS:/mnt/c/WINDOWS/System32/Wbem:/mnt/c/WINDOWS/System32/WindowsPowerShell/v1.0/:/mnt/c/WINDOWS/System32/OpenSSH/:/mnt/c/ProgramData/UNIVALI/Portugol Studio:/mnt/c/Program Files/Git/cmd:/mnt/c/Users/Usuario/.local/bin:/mnt/c/Users/Usuario/AppData/Local/Microsoft/WindowsApps:/mnt/c/Users/Usuario/AppData/Local/Programs/Microsoft VS Code/bin:/mnt/c/Users/Usuario/AppData/Local/Programs/Microsoft VS Code/bin/copilot-shim:/mnt/c/Users/Usuario/AppData/Local/Python/bin:/snap/bin)
```

![print do echo $PATH](![alt text](p1-4-path.png))

**Explicação:** ( 24 diretórios, e o primeiro da lista é o /usr/local/sbin. A ordem importa porque o sistema procura os comandos sequencialmente da esquerda para a direita.)

### 1.5 · `ls -la ~`

```text
(total 64
drwxr-x--- 8 akami akami 4096 Nov 25 19:40 .
drwxr-xr-x 3 root  root  4096 Sep  2 14:59 ..
-rw------- 1 akami akami 7043 Nov 26 05:03 .bash_history
-rw-r--r-- 1 akami akami  220 Sep  2 14:59 .bash_logout
-rw-r--r-- 1 akami akami 3771 Sep  2 14:59 .bashrc
drwxr-x--- 4 akami akami 4096 Sep  2 15:00 .cache
drwxr-x--- 3 akami akami 4096 Sep  2 15:00 .config
-rw-r--r-- 1 akami akami  101 Sep 16 19:28 .gitconfig
drwxr-xr-x 2 akami akami 4096 Sep 23 14:02 .landscape
-rw------- 1 akami akami   20 Nov 25 19:40 .lesshst
drwx------ 3 akami akami 4096 Sep  9 21:16 .local
-rw-rw-r-- 1 akami akami    0 Dec  2 16:16 .motd_shown
-rw-r--r-- 1 akami akami  807 Sep  2 14:59 .profile
drwx------ 2 akami akami 4096 Sep 16 21:24 .ssh
-rw------- 1 akami akami 1048 Sep  9 21:20 .viminfo
drwxr-xr-x 3 akami akami 4096 Sep  9 19:22 es-aula-04)
```

![print do ls -la ~](![alt text](p1-5-ls.png))

**Explicação:**  .bashrc: Armazena configurações pessoais do terminal (como atalhos, aliases e ajustes na variável PATH) que são carregadas toda vez que você abre uma sessão do shell.
.gitconfig: Guarda as configurações globais do Git para o seu usuário, incluindo seu nome, e-mail e preferências de uso para os repositórios.
.bashrc (-rw-r--r--): O - inicial indica que é um arquivo comum. O dono (akami) tem leitura e escrita (rw-), o grupo (akami) tem apenas leitura (r--) e os outros usuários têm apenas leitura (r--))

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

![print do apt-cache depends git](![alt text](p1-6-apt-depends.png))

**Explicação:** (libc6, libcurl3t64-gnutls e zlib1g.  libc6: É a biblioteca padrão da linguagem C no Linux, essencial para que os programas consigam se comunicar com o núcleo (kernel) do sistema operacional.
 libcurl3t64-gnutls: Permite que o Git faça transferências de dados pela rede via protocolos como HTTP e HTTPS (usada em comandos como git clone, git pull e git push).
 zlib1g: Biblioteca de compressão de dados usada pelo Git para compactar arquivos e otimizar o armazenamento dos commits no repositório.)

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
(mkdir -p ~/tf14 && cd ~/tf14
akami@DESKTOP-CBBCMPK:~/tf14$ ls -l
total 0
akami@DESKTOP-CBBCMPK:~/tf14$ echo 'echo "deploy ok"' > deploy.sh
akami@DESKTOP-CBBCMPK:~/tf14$ ls -l
total 4
-rw-r--r-- 1 akami akami 17 Dec  2 16:55 deploy.sh
akami@DESKTOP-CBBCMPK:~/tf14$ ls -l deploy.sh
-rw-r--r-- 1 akami akami 17 Dec  2 16:55 deploy.sh
akami@DESKTOP-CBBCMPK:~/tf14$ ./deploy.sh
-bash: ./deploy.sh: Permission denied
akami@DESKTOP-CBBCMPK:~/tf14$ chmod u+x deploy.sh
akami@DESKTOP-CBBCMPK:~/tf14$ ls -l deploy.sh
-rwxr--r-- 1 akami akami 17 Dec  2 16:55 deploy.sh
akami@DESKTOP-CBBCMPK:~/tf14$ ./deploy.sh
deploy ok
akami@DESKTOP-CBBCMPK:~/tf14$ chmod 644 deploy.sh
akami@DESKTOP-CBBCMPK:~/tf14$ ls -l deploy.sh
-rw-r--r-- 1 akami akami 17 Dec  2 16:55 deploy.sh
akami@DESKTOP-CBBCMPK:~/tf14$ chmod 755 deploy.sh
akami@DESKTOP-CBBCMPK:~/tf14$ ls -l deploy.sh
-rwxr-xr-x 1 akami akami 17 Dec  2 16:55 deploy.sh
akami@DESKTOP-CBBCMPK:~/tf14$ chmod 600 deploy.sh
akami@DESKTOP-CBBCMPK:~/tf14$ ls -l deploy.sh
-rw------- 1 akami akami 17 Dec  2 16:55 deploy.sh)
```

![print das permissões](p2-permissoes.png)

**Explicação:** 1 Por que deu Permission denied: Arquivos recém-criados no Linux vêm sem permissão de execução (x) por padrão para evitar que códigos rodem acidentalmente.
2 O que o chmod u+x mudou: Adicionou a letra x (execução) para o dono (user), mudando a sequência de -rw-r--r-- para -rwxr--r--.
3 Leitura e uso das permissões numéricas:
	• 644 (-rw-r--r--): Dono lê e escreve; grupo e outros apenas leem. Usada em arquivos comuns de texto, código-fonte e configurações.
	• 755 (-rwxr-xr-x): Dono lê, escreve e executa; grupo e outros apenas leem e executam. Usada em scripts executáveis e diretórios públicos.
	• 600 (-rw-------): Apenas o dono lê e escreve; grupo e outros não têm acesso algum. Usada em arquivos confidenciais, como senhas e chaves privadas.
4 Por que a chave SSH privada exige 600: Para impedir que outros usuários do sistema leiam ou copiem sua chave secreta; se as permissões estiverem abertas demais, o próprio SSH recusa a conexão por segurança.)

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
(Hit:1 http://archive.ubuntu.com/ubuntu resolute InRelease
Get:2 http://archive.ubuntu.com/ubuntu resolute-updates InRelease [137 kB]
Get:3 http://security.ubuntu.com/ubuntu resolute-security InRelease [137 kB]
Get:4 http://archive.ubuntu.com/ubuntu resolute-backports InRelease [137 kB]
Get:5 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 Packages [935 kB]
Get:6 http://archive.ubuntu.com/ubuntu resolute-updates/main Translation-en [208 kB]
Get:7 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 Components [110 kB]
Get:8 http://archive.ubuntu.com/ubuntu resolute-updates/universe amd64 Packages [433 kB]
Get:9 http://archive.ubuntu.com/ubuntu resolute-updates/universe Translation-en [140 kB]
Get:10 http://archive.ubuntu.com/ubuntu resolute-updates/universe amd64 Components [208 kB]...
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
Homepage: http://oldmanprogrammer.net/source.php?dir=projects/tree
Task: xubuntu-desktop, lubuntu-desktop, ubuntu-mate-core, ubuntu-mate-desktop, ubuntu-budgie-desktop-minimal, ubuntu-budgie-desktop, ubuntu-budgie->
Download-Size: 53.5 kB
APT-Sources: http://archive.ubuntu.com/ubuntu resolute/universe amd64 Packages
Description: displays an indented directory tree, in color
 Tree is a recursive directory listing command that produces a depth indented
 listing of files, which is colorized ala dircolors if the LS_COLORS environment
 variable is set and output is to tty...
 tree
  Depends: libc6
  Installing:
  tree

Summary:
  Upgrading: 0, Installing: 1, Removing: 0, Not Upgrading: 10
  Download size: 53.5 kB
  Space needed: 125 kB / 1024 GB available

Get:1 http://archive.ubuntu.com/ubuntu resolute/universe amd64 tree amd64 2.3.1-1 [53.5 kB]
Fetched 53.5 kB in 2s (35.3 kB/s)
Selecting previously unselected package tree.
(Reading database ... 35988 files and directories currently installed.)
Preparing to unpack .../tree_2.3.1-1_amd64.deb ...
Unpacking tree (2.3.1-1) ...
Setting up tree (2.3.1-1) ...
Processing triggers for man-db (2.13.1-1build1) ...
/usr/bin/tree
tree v2.3.1 © 1996 - 2026 by Steve Baker, Thomas Moore, Francesc Rocher, Florian Sesser, Kyosuke Tokoro)
```

![print do apt](![alt text](p3-apt.png))

**Explicação:** (1 Diferença entre apt update e apt upgrade (e a ordem): O apt update apenas atualiza a lista local com as versões mais recentes disponíveis nos repositórios. O apt upgrade baixa e instala essas novas versões no sistema. A ordem importa porque, sem o update antes, o sistema não sabe que existem atualizações para baixar.
2 Dependências do tree (apt-cache depends): Ele depende apenas da libc6, que é a biblioteca padrão da linguagem C no Linux necessária para o programa se comunicar com o sistema.
3 Diretório do binário: O binário do tree é instalado no diretório /usr/bin (/usr/bin/tree).
4 O que mudou no segundo which tree: Depois do remove, o comando não retorna nenhuma saída (fica em branco), pois o executável foi apagado do /usr/bin e não existe mais nos diretórios do PATH)
