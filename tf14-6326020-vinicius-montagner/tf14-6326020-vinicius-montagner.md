# TF 14 · Linux Básico

Nome: Vinicius Morais Montagner da Silva
RA: 6326020
GitHub: https://github.com/vinemorais96

> Rode tudo no **terminal do WSL (Ubuntu)**, no seu computador. Em cada item, cole o **comando** e a
> **saída** num bloco de código, **tire o print** (com o seu usuário e o prompt visíveis) e salve com o nome
> indicado **neste diretório**, e escreva a explicação em texto corrido, com as suas palavras. Apague
> as linhas entre parênteses ao responder. Não cole conteúdo de chaves SSH nem senhas.

---

## Parte 1 · Diário de terminal

Rode cada comando, cole a saída e explique o que ela mostra.

### 1.1 · `uname -a`

```text
$ uname -a
Linux VMGM 6.18.33.2-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Thu Jun 18 21:54:43 UTC 2026 x86_64 GNU/Linux
```

![print do uname -a](p1-1-uname.png)

**Explicação:** O sistema utiliza o kernel Linux na versão `6.18.33.2-microsoft-standard-WSL2` (arquitetura `x86_64` no WSL2) e o nome da máquina é `VMGM`.

### 1.2 · `id`

```text
$ id
uid=1000(vinem) gid=1000(vinem) groups=1000(vinem),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users)
```

![print do id](p1-2-id.png)

**Explicação:** O meu utilizador é `vinem` (`uid=1000`) e pertenço aos grupos `vinem`, `adm`, `cdrom`, `sudo`, `dip`, `plugdev` e `users`. O grupo `sudo` permite executar comandos administrativos com privilégios de superutilizador (`root`).

### 1.3 · `which git curl unzip`

```text
$ which git curl unzip
/usr/bin/git
/usr/bin/curl
```

![print do which git curl unzip](p1-3-which.png)

**Explicação:** Tanto o `git` quanto o `curl` estão instalados no diretório `/usr/bin` (`/usr/bin/git` e `/usr/bin/curl`). O `unzip` não apareceu na saída porque ainda não está instalado no sistema; para instalá-lo, basta executar `sudo apt install unzip`.

### 1.4 · `echo $PATH`

```text
$echo$PATH
/home/vinem/.vscode-server/bin/661626d0e72f97806550790a98fb87116c9db825/bin/remote-cli:/home/vinem/.nvm/versions/node/v24.21.0/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/usr/lib/wsl/lib:/mnt/c/Program Files/WindowsApps/MicrosoftCorporationII.WindowsSubsystemForLinux_2.7.13.0_x64__8wekyb3d8bbwe:/mnt/c/WINDOWS/system32:/mnt/c/WINDOWS:/mnt/c/WINDOWS/System32/Wbem:/mnt/c/WINDOWS/System32/WindowsPowerShell/v1.0/:/mnt/c/WINDOWS/System32/OpenSSH/:/mnt/c/Program Files/Git/cmd:/mnt/c/Users/vinem/.local/bin:/mnt/c/Users/vinem/AppData/Local/Microsoft/WindowsApps:/mnt/c/Users/vinem/AppData/Local/Programs/Microsoft VS Code/bin:/mnt/c/Users/vinem/AppData/Local/Python/bin:/mnt/c/Users/vinem/AppData/Local/Programs/Microsoft VS Code/bin/copilot-shim:/snap/bin:/home/vinem/.vscode-server/data/User/globalStorage/github.copilot-chat/debugCommand:/home/vinem/.vscode-server/bin/661626d0e72f97806550790a98fb87116c9db825/bin/copilot-shim
```

![print do echo $PATH](p1-4-path.png)

**Explicação:** Existem 26 diretórios listados no `$PATH`, sendo o primeiro `/home/vinem/.vscode-server/bin/661626d0e72f97806550790a98fb87116c9db825/bin/remote-cli`. A ordem importa porque o terminal procura os executáveis da esquerda para a direita e executa o primeiro binário correspondente que encontrar.

### 1.5 · `ls -la ~`

```text
$ ls -la ~
total 100
drwxr-x--- 15 vinem vinem  4096 Nov 29 18:18 .
drwxr-xr-x  3 root  root   4096 Sep  9 19:33 ..
-rw-------  1 vinem vinem 13327 Nov 29 08:48 .bash_history
-rw-r--r--  1 vinem vinem   220 Sep  9 19:33 .bash_logout
-rw-r--r--  1 vinem vinem  4073 Sep  9 20:11 .bashrc
drwxr-x---  6 vinem vinem  4096 Sep 10 00:27 .cache
drwxr-x---  5 vinem vinem  4096 Nov 29 18:23 .config
drwx------  6 vinem vinem  4096 Nov  3 21:08 .copilot
drwxr-xr-x  3 vinem vinem  4096 Sep  9 19:43 .dotnet
-rw-r--r--  1 vinem vinem    95 Sep 10 00:25 .gitconfig
drwxr-xr-x  2 vinem vinem  4096 Oct 31 09:45 .landscape
-rw-------  1 vinem vinem    20 Nov  8 21:38 .lesshst
drwx------  3 vinem vinem  4096 Sep 10 21:05 .local
-rw-rw-r--  1 vinem vinem     0 Nov 29 08:47 .motd_shown
drwxr-xr-x  3 vinem vinem  4096 Sep  9 19:50 .npm
drwxr-xr-x  8 vinem vinem  4096 Sep  9 19:45 .nvm
-rw-r--r--  1 vinem vinem   807 Sep  9 19:33 .profile
drwx------  2 vinem vinem  4096 Oct 24 19:30 .ssh
drwxr-xr-x  5 vinem vinem  4096 Sep  9 19:43 .vscode-server
-rw-r--r--  1 vinem vinem   183 Nov 29 18:22 .wget-hsts
drwxr-xr-x  2 vinem vinem  4096 Sep  9 19:50 meu-projeto
drwxr-xr-x  3 vinem vinem  4096 Oct 24 18:57 projetos
drwxr-xr-x 21 vinem vinem  4096 Nov 29 18:20 unifaat-es-2026
```

![print do ls -la ~](p1-5-ls.png)

**Explicação:** Entre os itens ocultos estão a pasta `.ssh`, que armazena as chaves SSH utilizadas para autenticação remota no GitHub, e o ficheiro `.profile`, que carrega variáveis de ambiente e configurações da sessão do utilizador. Analisando as permissões de `.ssh` (`drwx------`), o `d` indica que é um diretório, `rwx` dá permissão total (leitura, escrita e execução) apenas ao dono (`vinem`), enquanto `---` e `---` bloqueiam qualquer acesso ao grupo e a outros utilizadores.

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

**Explicação:** Três dependências do `git` são a `libc6` (biblioteca padrão da linguagem C necessária para programas em Linux), a `libcurl3t64-gnutls` (responsável pelas transferências de dados via protocolos HTTP/HTTPS) e o `perl` (interpretador usado por diversos comandos e scripts internos do Git). O gestor de pacotes descarrega e instala todas as dependências automaticamente de uma só vez para evitar falhas por bibliotecas em falta e garantir que o programa funcione imediatamente.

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
$ mkdir -p ~/tf14 && cd ~/tf14
$ echo 'echo "deploy ok"' > deploy.sh
$ ls -l deploy.sh
-rw-r--r-- 1 vinem vinem 17 Nov 29 19:18 deploy.sh
$ ./deploy.sh
bash: ./deploy.sh: Permission denied
$ chmod u+x deploy.sh
$ ls -l deploy.sh
-rwxr--r-- 1 vinem vinem 17 Nov 29 19:18 deploy.sh
$ ./deploy.sh
deploy ok
$ chmod 644 deploy.sh
$ ls -l deploy.sh
-rw-r--r-- 1 vinem vinem 17 Nov 29 19:18 deploy.sh
$ chmod 755 deploy.sh
$ ls -l deploy.sh
-rwxr-xr-x 1 vinem vinem 17 Nov 29 19:18 deploy.sh
$ chmod 600 deploy.sh
$ ls -l deploy.sh
-rw------- 1 vinem vinem 17 Nov 29 19:18 deploy.sh
```

![print das permissões](p2-permissoes.png)

**Explicação:** (1) O primeiro `./deploy.sh` deu `Permission denied` porque todo ficheiro criado no Linux nasce sem permissão de execução (`x`) por segurança. (2) O comando `chmod u+x` ativou o bit de execução (`x`) para o utilizador dono (`u`), alterando o `ls -l` de `-rw-r--r--` para `-rwxr--r--`. (3) O modo `644` (`rw-r--r--`) dá leitura e escrita ao dono e apenas leitura para grupo e outros, usado em ficheiros comuns de texto e configuração; o `755` (`rwxr-xr-x`) dá controlo total ao dono e leitura/execução para grupo e outros, usado em scripts executáveis e pastas; o `600` (`rw-------`) permite leitura e escrita apenas ao dono, usado em ficheiros confidenciais. (4) A chave SSH privada exige `600` para impedir que outros utilizadores do sistema leiam ou copiem a credencial de autenticação.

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
Reading package lists... Done
Building dependency tree... Done
(...)
$ apt show tree
Package: tree
Version: 2.3.1-1
Priority: optional
Section: universe/utils
Origin: Ubuntu
Installed-Size: 125 kB
Depends: libc6 (>= 2.38)
Description: displays an indented directory tree, in color
(...)
$ apt-cache depends tree
tree
  Depends: libc6
$ sudo apt install tree -y
Setting up tree (2.3.1-1) ...
$ which tree
/usr/bin/tree
$ tree --version
tree v2.3.1 (c) 1996 - 2026 by Steve Baker, Thomas Moore, Francesc Rocher, Florian Sesser, Kyosuke Tokoro
$ sudo apt remove tree -y
Removing tree (2.3.1-1) ...
$ which tree
```

![print do apt](p3-apt.png)

**Explicação:** (1) O `apt update` apenas atualiza a lista local de pacotes e versões disponíveis nos repositórios, enquanto o `apt upgrade` efetivamente descarrega e instala as atualizações; a ordem importa porque o sistema precisa conhecer as versões mais recentes antes de instalá-las. (2) Segundo o `apt-cache depends`, o `tree` depende da biblioteca `libc6`. (3) O binário foi instalado no diretório `/usr/bin` (`/usr/bin/tree`). (4) No segundo `which tree`, após o `remove`, o comando não retornou nenhum caminho, indicando que o executável foi removido do sistema.
