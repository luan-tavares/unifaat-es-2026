# TF 14 · Linux Básico

Nome: Daniel Andrade de Carvalho
RA: 6326017
GitHub: https://github.com/MachineXPC

> Rode tudo no **terminal do WSL (Ubuntu)**, no seu computador. Em cada item, cole o **comando** e a
> **saída** num bloco de código, **tire o print** (com o seu usuário e o prompt visíveis) e salve com o nome
> indicado **neste diretório**, e escreva a explicação em texto corrido, com as suas palavras. Apague
> as linhas entre parênteses ao responder. Não cole conteúdo de chaves SSH nem senhas.

---

## Parte 1 · Diário de terminal

Rode cada comando, cole a saída e explique o que ela mostra.

### 1.1 · `uname -a`

```text
Linux Machine2026 6.18.58.1-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Tue Oct 27 00:24:11 UTC 2026 x86_64 GNU/Linux
```

![print do uname -a](p1-1-uname.png)

**Explicação:** O kernel em uso é o Linux 6.18.58.1-microsoft-standard-WSL2, ou seja, um kernel Linux feito pela Microsoft para rodar dentro do WSL2, e a arquitetura é x86_64. O nome da máquina (hostname) é Machine2026.

### 1.2 · `id`

```text
uid=1000(machinexpc) gid=1000(machinexpc) groups=1000(machinexpc),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users)
```

![print do id](p1-2-id.png)

**Explicação:** Meu usuário é machinexpc, com uid 1000, e o grupo principal tem o mesmo nome. Além dele, estou em adm, cdrom, sudo, dip, plugdev e users. O grupo sudo é o que me permite rodar comandos como administrador (root) usando o `sudo` na frente, depois de digitar a minha senha, por exemplo para instalar pacotes.

### 1.3 · `which git curl unzip`

```text
/usr/bin/git
/usr/bin/curl
```

![print do which git curl unzip](p1-3-which.png)

**Explicação:** O `git` está em /usr/bin/git e o `curl` em /usr/bin/curl. O `unzip` não apareceu na saída, o que significa que ele não está instalado (ou não está em nenhum diretório do PATH), e por isso o comando terminou com erro. Para instalar basta rodar `sudo apt install unzip`.

### 1.4 · `echo $PATH`

```text
/home/machinexpc/.local/bin:/home/machinexpc/.local/charles-tools/bin:/home/machinexpc/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/usr/lib/wsl/lib:/mnt/c/Program Files/WindowsApps/MicrosoftCorporationII.WindowsSubsystemForLinux_3.0.5.0_x64__8wekyb3d8bbwe:/mnt/c/WINDOWS/system32:/mnt/c/WINDOWS:/mnt/c/WINDOWS/System32/Wbem:/mnt/c/WINDOWS/System32/WindowsPowerShell/v1.0/:/mnt/c/WINDOWS/System32/OpenSSH/:/mnt/c/Program Files/dotnet/:/mnt/c/Program Files/Git/cmd:/mnt/c/Program Files/WSL/:/mnt/c/Users/Dell/AppData/Local/Programs/Python/Python313/Scripts/:/mnt/c/Users/Dell/AppData/Local/Programs/Python/Python313/:/mnt/c/Users/Dell/AppData/Local/Programs/Python/Launcher/:/mnt/c/Users/Dell/AppData/Local/Microsoft/WindowsApps:/mnt/c/Users/Dell/AppData/Local/Programs/Microsoft VS Code/bin:/mnt/c/Users/Dell/AppData/Local/Google/Cloud SDK/google-cloud-sdk/bin:/mnt/c/Users/Dell/AppData/Local/Microsoft/WinGet/Packages/BrechtSanders.WinLibs.POSIX.UCRT_Microsoft.Winget.Source_8wekyb3d8bbwe/mingw64/bin:/snap/bin
```

![print do echo $PATH](p1-4-path.png)

**Explicação:** O PATH tem 29 diretórios separados por dois-pontos, e vários deles (os que começam com /mnt/c) são do Windows, que o WSL herda. O primeiro é /home/machinexpc/.local/bin, que por sinal aparece duas vezes na lista. A ordem importa porque o shell procura o comando da esquerda para a direita e executa o primeiro que encontrar: se existir dois binários com o mesmo nome, vale o do diretório que aparece antes, e isso permite que um programa do meu usuário se sobreponha ao do sistema.

### 1.5 · `ls -la ~`

```text
total 1240
drwxr-x--- 28 machinexpc machinexpc   4096 Dec  6 21:36 .
drwxr-xr-x  3 root       root         4096 Nov  4 20:35 ..
-rw-------  1 machinexpc machinexpc  69975 Dec  4 23:27 .bash_history
-rw-r--r--  1 machinexpc machinexpc    220 Nov  4 20:35 .bash_logout
-rw-r--r--  1 machinexpc machinexpc   3859 Dec  1 19:45 .bashrc
drwxr-x--- 14 machinexpc machinexpc   4096 Dec  2 09:40 .cache
drwxr-xr-x 15 machinexpc machinexpc   4096 Dec  4 23:24 .claude
-rw-------  1 machinexpc machinexpc 198533 Dec  4 23:27 .claude.json
drwxr-x---  8 machinexpc machinexpc   4096 Dec  4 22:38 .config
drwx------  4 machinexpc machinexpc   4096 Nov  9 18:48 .copilot
-rw-r--r--  1 machinexpc machinexpc    259 Nov 27 22:20 .gitconfig
-rw-------  1 machinexpc machinexpc     83 Dec  6 21:36 .lesshst
drwxr-xr-x  6 machinexpc machinexpc   4096 Nov 29 18:03 .local
-rw-rw-r--  1 machinexpc machinexpc      0 Dec  6 21:26 .motd_shown
drwxr-xr-x  5 machinexpc machinexpc   4096 Nov 27 22:22 .npm
-rw-r--r--  1 machinexpc machinexpc    807 Nov  4 20:35 .profile
drwx------  2 machinexpc machinexpc   4096 Nov  9 21:10 .ssh
drwxr-xr-x  5 machinexpc machinexpc   4096 Nov  9 18:48 .vscode-server
-rw-r--r--  1 machinexpc machinexpc    183 Nov  9 18:48 .wget-hsts
drwxr-xr-x  2 machinexpc machinexpc   4096 Dec  1 21:35 anel-backups
drwxr-xr-x 15 machinexpc machinexpc   4096 Dec  4 23:23 anel-builder
drwxr-xr-x 18 machinexpc machinexpc   4096 Dec  2 11:17 anel-do-poder
drwx------  2 machinexpc machinexpc   4096 Nov 29 18:09 charles-backup-eq6ngY
drwx------  2 machinexpc machinexpc   4096 Nov 29 18:07 charles-conexao-5Y0elN
drwx------  3 machinexpc machinexpc   4096 Nov 29 17:41 charles-construcao-cecNJv
drwxr-xr-x 18 machinexpc machinexpc   4096 Nov 30 23:37 charles-oficial
drwxr-xr-x 18 machinexpc machinexpc   4096 Nov 28 23:39 charles-v1
-rw-r--r--  1 machinexpc machinexpc  32032 Nov 29 05:34 charles-v3-log.txt
drwxr-xr-x 21 machinexpc machinexpc   4096 Nov 30 23:26 charles-v3-nemotron
-rwxr-xr-x  1 machinexpc machinexpc  66916 Nov 27 22:22 charles-v3-prompt-mestre.md
drwxr-xr-x 15 machinexpc machinexpc   4096 Nov 29 15:37 charles-v3.0
drwxr-xr-x  2 machinexpc machinexpc   4096 Dec  2 09:12 logs
drwxr-xr-x 14 machinexpc machinexpc   4096 Dec  2 21:38 nemo-builder
-rw-r--r--  1 machinexpc machinexpc 731743 Dec  2 20:01 nemo-builder-backup-2026-12-02.tgz
-rw-r--r--  1 machinexpc machinexpc  11486 Dec  2 20:01 prompt-nemo.md
drwxr-xr-x  2 machinexpc machinexpc   4096 Nov 27 22:26 py313bin
drwxr-xr-x  2 machinexpc machinexpc   4096 Nov 11 20:51 repoluan
-rwxr-xr-x  1 machinexpc machinexpc   1910 Nov 27 22:37 rodar-v3.sh
drwxr-xr-x  4 machinexpc machinexpc   4096 Nov  9 18:49 tf-08
drwxr-xr-x  2 machinexpc machinexpc   4096 Dec  6 21:26 tf14
drwxr-xr-x 18 machinexpc machinexpc   4096 Nov 11 20:51 unifaat-es-2026
drwxr-xr-x  2 machinexpc machinexpc   4096 Dec  2 09:16 workspace
```

![print do ls -la ~](p1-5-ls.png)

**Explicação:** O `.bashrc` é o arquivo de configuração do Bash, lido toda vez que abro um terminal, onde ficam aliases, o prompt e ajustes do PATH. O `.gitconfig` guarda a configuração global do Git, como o nome e o e-mail usados nos commits. Pegando a pasta `.ssh`, as permissões são `drwx------`: o `d` indica que é um diretório; o dono (machinexpc) tem `rwx`, ou seja, ler, escrever e entrar na pasta; o grupo tem `---` e os outros também `---`, sem nenhum acesso. Isso é o esperado, porque ali ficam as minhas chaves SSH e só eu devo acessá-las.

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

**Explicação:** Três dependências do git são: `libc6`, a biblioteca C padrão, da qual praticamente todo programa do Linux depende; `libcurl3t64-gnutls`, que dá ao git a capacidade de falar HTTP e HTTPS, usada em clone, fetch e push; e `zlib1g`, biblioteca de compressão usada para guardar os objetos do repositório. Também aparecem `perl` (alguns comandos do git são scripts em Perl) e `git-man` (as páginas de manual). O gerenciador de pacotes traz tudo de uma vez porque cada pacote declara do que precisa para funcionar, e o apt resolve essa árvore sozinho, evitando que eu tenha de descobrir e instalar uma a uma as peças que faltam.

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
$ ls -l deploy.sh
-rw-r--r-- 1 machinexpc machinexpc 17 Dec  6 21:49 deploy.sh
$ ./deploy.sh
-bash: ./deploy.sh: Permission denied
$ chmod u+x deploy.sh
$ ls -l deploy.sh
-rwxr--r-- 1 machinexpc machinexpc 17 Dec  6 21:49 deploy.sh
$ ./deploy.sh
deploy ok
$ chmod 644 deploy.sh
$ ls -l deploy.sh
-rw-r--r-- 1 machinexpc machinexpc 17 Dec  6 21:49 deploy.sh
$ chmod 755 deploy.sh
$ ls -l deploy.sh
-rwxr-xr-x 1 machinexpc machinexpc 17 Dec  6 21:49 deploy.sh
$ chmod 600 deploy.sh
$ ls -l deploy.sh
-rw------- 1 machinexpc machinexpc 17 Dec  6 21:49 deploy.sh
```

![print das permissões](p2-permissoes.png)

**Explicação:** (1) O primeiro `./deploy.sh` deu `Permission denied` porque o arquivo foi criado só com `-rw-r--r--`: ninguém tem a permissão `x` (executar), e o Linux não executa um arquivo sem ela, mesmo que o conteúdo seja um script válido. (2) O `chmod u+x` acrescentou o `x` para o dono (user): o `ls -l` passou de `-rw-r--r--` para `-rwxr--r--`, e aí o script rodou e imprimiu `deploy ok`. (3) `644` é `rw-r--r--`: o dono lê e escreve, grupo e outros só leem, o que serve para arquivos comuns, como documentos e configurações. `755` é `rwxr-xr-x`: o dono lê, escreve e executa, e grupo e outros leem e executam, o que serve para scripts e programas que todos podem rodar e para diretórios. `600` é `rw-------`: só o dono lê e escreve, e é usado para arquivos pessoais e sensíveis. (4) A chave SSH privada exige `600` porque ela é a minha identidade: se o grupo ou outros usuários puderem lê-la, qualquer um poderia se passar por mim, e por isso o próprio SSH se recusa a usar uma chave com permissões abertas demais.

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
Hit:1 http://archive.ubuntu.com/ubuntu resolute InRelease
Hit:2 http://archive.ubuntu.com/ubuntu resolute-updates InRelease
Hit:3 http://security.ubuntu.com/ubuntu resolute-security InRelease
Hit:4 http://archive.ubuntu.com/ubuntu resolute-backports InRelease
All packages are up to date.
The following package was automatically installed and is no longer required:
  libllvm21
Use 'sudo apt autoremove' to remove it.

Get more security updates through Ubuntu Pro with 'esm-apps' enabled:
(...)
Summary:
  Upgrading: 0, Installing: 0, Removing: 0, Not Upgrading: 0

$ apt show tree | head -10

WARNING: apt does not have a stable CLI interface. Use with caution in scripts.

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

$ apt-cache depends tree
tree
  Depends: libc6

$ sudo apt install tree -y
The following package was automatically installed and is no longer required:
  libllvm21
Use 'sudo apt autoremove' to remove it.

Installing:
  tree

Summary:
  Upgrading: 0, Installing: 1, Removing: 0, Not Upgrading: 0
(...)

$ which tree
/usr/bin/tree

$ tree --version
tree v2.3.1 © 1996 - 2026 by Steve Baker, Thomas Moore, Francesc Rocher, Florian Sesser, Kyosuke Tokoro

$ sudo apt remove tree -y
The following package was automatically installed and is no longer required:
  libllvm21
Use 'sudo apt autoremove' to remove it.

REMOVING:
  tree

Summary:
  Upgrading: 0, Installing: 0, Removing: 1, Not Upgrading: 0
(...)

$ which tree
(sem saída)
```

![print do apt](p3-apt.png)
![print do apt (2)](p3-apt-2.png)
![print do apt (3)](p3-apt-3.png)

**Explicação:** (1) O `apt update` só atualiza o catálogo, isto é, a lista local de pacotes e versões disponíveis nos repositórios, e não instala nada. O `apt upgrade` é o que de fato atualiza os programas já instalados para as versões que o catálogo indica. A ordem importa porque, se eu rodar o `upgrade` sem o `update`, o apt trabalha com um catálogo desatualizado e pode não enxergar as versões novas. (2) Segundo o `apt-cache depends tree`, o `tree` depende apenas da `libc6`, a biblioteca C padrão, que já vem no sistema. (3) O binário foi instalado em /usr/bin/tree, o mesmo diretório de comandos como `git` e `curl`, que está no PATH. (4) Depois do `remove`, o segundo `which tree` não imprime mais nada e termina com erro, porque o binário saiu do /usr/bin e o shell não o encontra mais em nenhum diretório do PATH, ao contrário do primeiro `which`, que mostrava o caminho.
