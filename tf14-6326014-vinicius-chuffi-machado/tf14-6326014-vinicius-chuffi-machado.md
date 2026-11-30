# TF 14 · Linux Básico

Nome: (Vinicius Chuffi Machado)
RA: (6326014)
GitHub: (https://github.com/ViniCMachado00)

> Rode tudo no **terminal do WSL (Ubuntu)**, no seu computador. Em cada item, cole o **comando** e a
> **saída** num bloco de código, **tire o print** (com o seu usuário e o prompt visíveis) e salve com o nome
> indicado **neste diretório**, e escreva a explicação em texto corrido, com as suas palavras. Apague
> as linhas entre parênteses ao responder. Não cole conteúdo de chaves SSH nem senhas.

---

## Parte 1 · Diário de terminal

Rode cada comando, cole a saída e explique o que ela mostra.

### 1.1 · `uname -a`

```text
(Linux PC 6.18.58.1-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Tue Oct 27 00:24:11 UTC 2026 x86_64 GNU/Linux)
```

![print do uname -a](p1-1-uname.png) 

**Explicação:** (Linux PC 6.18.58.1-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Tue Oct 27 00:24:11 UTC 2026 x86_64 GNU/Linux)

### 1.2 · `id`

```text
(uid=1000(vinic) gid=1000(vinic) groups=1000(vinic),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users))
```

![print do id](p1-2-id.png)

**Explicação:** (uid=1000(vinic) gid=1000(vinic) groups=1000(vinic),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users))

### 1.3 · `which git curl unzip`

```text
(/usr/bin/git
/usr/bin/curl)
```

![print do which git curl unzip](p1-3-which.png)

**Explicação:** (O comando mostra onde estão localizados os executáveis dos programas. O Git e o cURL estão no diretório /usr/bin. O unzip não apareceu na saída, indicando que seu executável não foi localizado pelo sistema. Para resolver, posso instalar o pacote utilizando o comando sudo apt install unzip.)

### 1.4 · `echo $PATH`

```text
(/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/usr/lib/wsl/lib:/mnt/c/Program Files/WindowsApps/MicrosoftCorporationII.WindowsSubsystemForLinux_3.0.5.0_x64__8wekyb3d8bbwe:/mnt/c/WINDOWS/system32:/mnt/c/WINDOWS:/mnt/c/WINDOWS/System32/Wbem:/mnt/c/WINDOWS/System32/WindowsPowerShell/v1.0/:/mnt/c/WINDOWS/System32/OpenSSH/:/mnt/c/Program Files/WSL/:/mnt/c/Program Files/Git/cmd:/mnt/c/Users/vinic/AppData/Local/Microsoft/WindowsApps:/mnt/c/Users/vinic/AppData/Local/Programs/Microsoft VS Code/bin:/mnt/c/Users/vinic/AppData/Local/GitHubCopilotCLI/:/mnt/c/Users/vinic/AppData/Local/Programs/Microsoft VS Code/bin/copilot-shim:/snap/bin)
```

![print do echo $PATH](p1-4-path.png)

**Explicação:** (O comando mostra os diretórios que estão configurados na variável PATH, onde o sistema procura os programas executáveis. No meu caso, existem 23 diretórios e o primeiro é /usr/local/sbin. A ordem importa porque o sistema procura os executáveis seguindo essa sequência, priorizando os diretórios que aparecem primeiro.)

### 1.5 · `ls -la ~`

```text
(total 76
drwxr-x--- 11 vinic vinic 4096 Nov 29 20:20 .
drwxr-xr-x  3 root  root  4096 Nov  8 20:06 ..
-rw-------  1 vinic vinic 7180 Nov 29 20:19 .bash_history
-rw-r--r--  1 vinic vinic  220 Nov  8 20:06 .bash_logout
-rw-r--r--  1 vinic vinic 3771 Nov  8 20:06 .bashrc
drwxr-x---  7 vinic vinic 4096 Nov 17 23:20 .cache
drwxr-x---  4 vinic vinic 4096 Nov 29 20:07 .config
drwx------  5 vinic vinic 4096 Nov 17 23:22 .copilot
drwxr-xr-x  3 vinic vinic 4096 Nov 29 20:11 .dotnet
-rw-r--r--  1 vinic vinic   71 Nov  8 21:23 .gitconfig
-rw-------  1 vinic vinic   20 Nov 29 20:20 .lesshst
drwx------  3 vinic vinic 4096 Nov  8 21:24 .local
-rw-rw-r--  1 vinic vinic    0 Nov 29 20:02 .motd_shown
-rw-r--r--  1 vinic vinic  807 Nov  8 20:06 .profile
drwx------  2 vinic vinic 4096 Nov 18 22:20 .ssh
drwxr-xr-x  5 vinic vinic 4096 Nov  8 21:22 .vscode-server
-rw-r--r--  1 vinic vinic  183 Nov 29 20:06 .wget-hsts
drwxr-xr-x 18 vinic vinic 4096 Nov 17 23:48 tf-11
drwxr-xr-x 22 vinic vinic 4096 Nov 29 20:20 unifaat-es-2026)
```

![print do ls -la ~](p1-5-ls.png)

**Explicação:** (O comando `ls -la ~` lista todos os arquivos e diretórios presentes na minha pasta pessoal, incluindo os ocultos, que começam com ponto (`.`). A opção `-l` exibe informações detalhadas, enquanto `-a` mostra também os arquivos ocultos.

Dois exemplos de arquivos e diretórios ocultos são:

- **`.bashrc`**: arquivo de configuração do Bash, utilizado para definir configurações e comandos que são carregados ao iniciar um terminal interativo.
- **`.ssh`**: diretório utilizado para armazenar arquivos relacionados a conexões SSH, como chaves de autenticação e configurações de acesso remoto.

Analisando as permissões do diretório `.ssh`, temos `drwx------`:
- `d`: indica que é um diretório.
- `rwx`: o proprietário pode ler, escrever e acessar o diretório.
- `---`: o grupo não possui permissões.
- `---`: outros usuários também não possuem permissões.

Isso significa que somente o proprietário possui acesso ao diretório `.ssh`, protegendo arquivos importantes, como chaves SSH.)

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

![print do apt-cache depends git](p1-6-apt-depends.png)

**Explicação:** (O comando `apt-cache depends git` mostra quais pacotes o Git precisa para funcionar.

Três exemplos de dependências são:

- **libc6**: fornece funções básicas utilizadas pelos programas do sistema.
- **libcurl3t64-gnutls**: permite que o Git faça comunicações pela internet.
- **zlib1g**: ajuda a compactar e descompactar dados.

O gerenciador de pacotes instala essas dependências automaticamente porque elas são necessárias para o funcionamento correto do Git. Assim, não precisamos instalar cada uma manualmente.)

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

vinic@PC:~/unifaat-es-2026$ mkdir -p ~/tf14 && cd ~/tf14
vinic@PC:~/tf14$ echo 'echo "deploy ok"' > deploy.sh
vinic@PC:~/tf14$ ls -l deploy.sh
-rw-r--r-- 1 vinic vinic 17 Nov 29 21:03 deploy.sh
vinic@PC:~/tf14$ ./deploy.sh
-bash: ./deploy.sh: Permission denied
vinic@PC:~/tf14$ chmod u+x deploy.sh
vinic@PC:~/tf14$ ls -l deploy.sh
-rwxr--r-- 1 vinic vinic 17 Nov 29 21:03 deploy.sh
vinic@PC:~/tf14$ ./deploy.sh
deploy ok
vinic@PC:~/tf14$ chmod 644 deploy.sh
ls -l deploy.sh
-rw-r--r-- 1 vinic vinic 17 Nov 29 21:03 deploy.sh
vinic@PC:~/tf14$ chmod 755 deploy.sh
ls -l deploy.sh
-rwxr-xr-x 1 vinic vinic 17 Nov 29 21:03 deploy.sh
vinic@PC:~/tf14$ chmod 600 deploy.sh
ls -l deploy.sh
-rw------- 1 vinic vinic 17 Nov 29 21:03 deploy.sh

```text
-rw-r--r-- 1 vinic vinic 17 Nov 29 21:03 deploy.sh
-bash: ./deploy.sh: Permission denied
-rwxr--r-- 1 vinic vinic 17 Nov 29 21:03 deploy.sh
deploy ok
-rw-r--r-- 1 vinic vinic 17 Nov 29 21:03 deploy.sh
-rwxr-xr-x 1 vinic vinic 17 Nov 29 21:03 deploy.sh
-rw------- 1 vinic vinic 17 Nov 29 21:03 deploy.sh
```

![print das permissões](p2-permissoes.png)

**Explicação:** 

No início, tentei executar o arquivo `deploy.sh`, mas apareceu o erro `Permission denied`, porque ele não tinha permissão de execução.

Depois, utilizei `chmod u+x deploy.sh` para liberar a execução para o dono do arquivo. Com isso, consegui executar o script e apareceu `deploy ok`.

Também testei as permissões 644, 755 e 600. O 644 permite leitura e escrita para o dono, e somente leitura para os outros. O 755 permite que todos leiam e executem, mas somente o dono pode escrever. Já o 600 permite que somente o dono leia e escreva.

A permissão 600 é importante para chaves SSH privadas, pois impede que outros usuários tenham acesso ao seu conteúdo.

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
([sudo: authenticate] Password:
sudo: Authentication failed, try again.
[sudo: authenticate] Password:
Hit:1 http://security.ubuntu.com/ubuntu resolute-security InRelease
Hit:2 http://archive.ubuntu.com/ubuntu resolute InRelease
Hit:3 http://archive.ubuntu.com/ubuntu resolute-updates InRelease
Hit:4 http://archive.ubuntu.com/ubuntu resolute-backports InRelease
9 packages can be upgraded. Run 'apt list --upgradable' to see them.
Get more security updates through Ubuntu Pro with 'esm-apps' enabled:
  python3-pip-whl python3-pip
Learn more about Ubuntu Pro at https://ubuntu.com/pro
Upgrading:
  distro-info            ibus-gtk3      libsqlite3-0         python3-software-properties  software-properties-common
  gtk-update-icon-cache  libibus-1.0-5  python3-distro-info  snapd

Summary:
  Upgrading: 9, Installing: 0, Removing: 0, Not Upgrading: 0
  Download size: 26.3 MB
  Freed space: 41.0 MB

Get:1 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 distro-info amd64 1.15ubuntu0.1 [19.0 kB]
Get:2 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 libsqlite3-0 amd64 3.46.1-9ubuntu0.4 [720 kB]
Get:3 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 python3-distro-info all 1.15ubuntu0.1 [6876 B]
Get:4 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 gtk-update-icon-cache amd64 4.22.4+ds-0ubuntu0.2 [42.7 kB]
Get:5 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 libibus-1.0-5 amd64 1.5.34~rc2-1ubuntu0.1 [181 kB]
Get:6 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 ibus-gtk3 amd64 1.5.34~rc2-1ubuntu0.1 [19.7 kB]
Get:7 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 software-properties-common all 0.120.2 [16.6 kB]
Get:8 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 python3-software-properties all 0.120.2 [28.9 kB]
Get:9 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 snapd amd64 2.78+ubuntu26.04 [25.3 MB]
Fetched 26.3 MB in 3s (9498 kB/s)
(Reading database ... 43545 files and directories currently installed.)
Preparing to unpack .../0-distro-info_1.15ubuntu0.1_amd64.deb ...
Unpacking distro-info (1.15ubuntu0.1) over (1.15) ...
Preparing to unpack .../1-libsqlite3-0_3.46.1-9ubuntu0.4_amd64.deb ...
Unpacking libsqlite3-0:amd64 (3.46.1-9ubuntu0.4) over (3.46.1-9ubuntu0.3) ...
Preparing to unpack .../2-python3-distro-info_1.15ubuntu0.1_all.deb ...
Unpacking python3-distro-info (1.15ubuntu0.1) over (1.15) ...
Preparing to unpack .../3-gtk-update-icon-cache_4.22.4+ds-0ubuntu0.2_amd64.deb ...
Unpacking gtk-update-icon-cache (4.22.4+ds-0ubuntu0.2) over (4.22.4+ds-0ubuntu0.1) ...
Preparing to unpack .../4-libibus-1.0-5_1.5.34~rc2-1ubuntu0.1_amd64.deb ...
Unpacking libibus-1.0-5:amd64 (1.5.34~rc2-1ubuntu0.1) over (1.5.34~rc2-1) ...
Preparing to unpack .../5-ibus-gtk3_1.5.34~rc2-1ubuntu0.1_amd64.deb ...
Unpacking ibus-gtk3:amd64 (1.5.34~rc2-1ubuntu0.1) over (1.5.34~rc2-1) ...
Preparing to unpack .../6-software-properties-common_0.120.2_all.deb ...
Unpacking software-properties-common (0.120.2) over (0.120.1) ...
Preparing to unpack .../7-python3-software-properties_0.120.2_all.deb ...
Unpacking python3-software-properties (0.120.2) over (0.120.1) ...
Preparing to unpack .../8-snapd_2.78+ubuntu26.04_amd64.deb ...
Unpacking snapd (2.78+ubuntu26.04) over (2.77.1+ubuntu26.04.2) ...
Setting up distro-info (1.15ubuntu0.1) ...
Setting up snapd (2.78+ubuntu26.04) ...
snapd.failure.service is a disabled or a static unit not running, not starting it.
snapd.gpio-chardev-setup.target is a disabled or a static unit not running, not starting it.
snapd.snap-repair.service is a disabled or a static unit not running, not starting it.
Setting up gtk-update-icon-cache (4.22.4+ds-0ubuntu0.2) ...
Setting up libsqlite3-0:amd64 (3.46.1-9ubuntu0.4) ...
Setting up libibus-1.0-5:amd64 (1.5.34~rc2-1ubuntu0.1) ...
Setting up python3-software-properties (0.120.2) ...
Setting up ibus-gtk3:amd64 (1.5.34~rc2-1ubuntu0.1) ...
Setting up python3-distro-info (1.15ubuntu0.1) ...
Setting up software-properties-common (0.120.2) ...
Processing triggers for libgtk-3-0t64:amd64 (3.24.52-0ubuntu1) ...
Processing triggers for libc-bin (2.43-2ubuntu2.7) ...
Processing triggers for man-db (2.13.1-1build1) ...
Processing triggers for dbus (1.16.2-2ubuntu4) ...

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
Task: xubuntu-desktop, lubuntu-desktop, ubuntu-mate-core, ubuntu-mate-desktop, ubuntu-budgie-desktop-minimal, ubuntu-budgie-desktop, u>
Download-Size: 53.5 kB
APT-Sources: http://archive.ubuntu.com/ubuntu resolute/universe amd64 Packages
Description: displays an indented directory tree, in color
Tree is a recursive directory listing command that produces a depth indented
listing of files, which is colorized ala dircolors if the LS_COLORS environment

tree
Depends: libc6

Installing:
  tree

Summary:
  Upgrading: 0, Installing: 1, Removing: 0, Not Upgrading: 0
  Download size: 53.5 kB
  Space needed: 125 kB / 1023 GB available

Get:1 http://archive.ubuntu.com/ubuntu resolute/universe amd64 tree amd64 2.3.1-1 [53.5 kB]
Fetched 53.5 kB in 1s (49.7 kB/s)
Selecting previously unselected package tree.
(Reading database ... 43546 files and directories currently installed.)
Preparing to unpack .../tree_2.3.1-1_amd64.deb ...
Unpacking tree (2.3.1-1) ...
Setting up tree (2.3.1-1) ...
Processing triggers for man-db (2.13.1-1build1) ...

/usr/bin/tree

tree v2.3.1 © 1996 - 2026 by Steve Baker, Thomas Moore, Francesc Rocher, Florian Sesser, Kyosuke Tokoro

REMOVING:
  tree

Summary:
  Upgrading: 0, Installing: 0, Removing: 1, Not Upgrading: 0
  Freed space: 125 kB

(Reading database ... 43551 files and directories currently installed.)
Removing tree (2.3.1-1) ...
Processing triggers for man-db (2.13.1-1build1) ...

[Which tree ficou vazio])
```

![print do apt](p3-apt.png)
![print do apt - continuação](p3-apt-2.png)
![print do apt - continuação 2](p3-apt-3.png)

**Explicação:** (1) qual é a diferença entre `apt update` e `apt upgrade`, e por que a ordem importa?
(2) do que o `tree` depende, segundo o `apt-cache depends`? (3) em que diretório o binário foi
instalado? (4) o que mudou no segundo `which tree`, depois do `remove`?)

Diferença entre apt update e apt upgrade: o update atualiza a lista de pacotes disponíveis; o upgrade instala as atualizações encontradas. A ordem importa porque precisamos atualizar a lista antes de instalar as versões mais recentes.



Dependências do tree: vamos identificar três dependências na saída de apt-cache depends tree e explicar para que servem.



Local do binário: vamos descobrir em qual diretório o executável foi instalado usando which tree.



Depois do remove: vamos comparar o resultado do primeiro e do segundo which tree para explicar o que mudou após a desinstalação.