# TF 14 · Linux Básico

Nome: Joyce Nascimento de Carvalho
RA: 6326057
GitHub: https://github.com/Joycencarvalho

> Rode tudo no **terminal do WSL (Ubuntu)**, no seu computador. Em cada item, cole o **comando** e a
> **saída** num bloco de código, **tire o print** (com o seu usuário e o prompt visíveis) e salve com o nome
> indicado **neste diretório**, e escreva a explicação em texto corrido, com as suas palavras. Apague
> as linhas entre parênteses ao responder. Não cole conteúdo de chaves SSH nem senhas.

---

## Parte 1 · Diário de terminal

Rode cada comando, cole a saída e explique o que ela mostra.

### 1.1 · `uname -a`

```text
Linux Dell 6.18.33.2-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Thu Jun 18 21:54:43 UTC 2026 x86_64 GNU/Linux
```

![print do uname -a](p1-1-uname.png)

**Explicação:**  O kernel em uso é a versão 6.18.33.2-microsoft-standard-WSL2 e nome da máquina é Dell.

### 1.2 · `id`

```text
uid=1000(joycencarvalho) gid=1000(joycencarvalho) groups=1000(joycencarvalho),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users)
```

![print do id](p1-2-id.png)

**Explicação:** Meu usuário é o 'joycencarvalho' e estou nos grupos joycencarvalho, adm, cdrom, sudo, dip, plugdev e users. O 'sudo' é o mais importante pois ele permite rodar comandos como administrador, exemplo: 'sudo apt install'.

### 1.3 · `which git curl unzip`

```text
/usr/bin/git
/usr/bin/curl
/usr/bin/unzip
```

![print do which git curl unzip](p1-3-which.png)

**Explicação:** Cada binário está no diretorio 'usr/bin' instalados pelo apt. Na primeira vez que rodei o unzip não apareceu porque ele não estava instalado, então instalei com 'sudo apt install unzip'

### 1.4 · `echo $PATH`

```text
/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/usr/lib/wsl/lib:/mnt/c/WINDOWS/system32:/mnt/c/WINDOWS:/mnt/c/WINDOWS/System32/Wbem:/mnt/c/WINDOWS/System32/WindowsPowerShell/v1.0/:/mnt/c/WINDOWS/System32/OpenSSH/:/mnt/c/ProgramData/UNIVALI/Portugol Studio:/mnt/c/Program Files/Git/cmd:/mnt/c/Users/joyce/AppData/Local/Programs/Python/Python314/Scripts/:/mnt/c/Users/joyce/AppData/Local/Programs/Python/Python314/:/mnt/c/Users/joyce/AppData/Local/Programs/Python/Launcher/:/mnt/c/Users/joyce/AppData/Local/Microsoft/WindowsApps:/mnt/c/Users/joyce/AppData/Local/Programs/Microsoft VS Code/bin:/mnt/c/Users/joyce/AppData/Local/Programs/Microsoft VS Code/bin/copilot-shim:/mnt/c/Users/joyce/AppData/Roaming/Code/User/globalStorage/github.copilot-chat/debugCommand:/mnt/c/Users/joyce/AppData/Local/Programs/Microsoft VS Code/bin/copilot-shim:/snap/bin
```

![print do echo $PATH](p1-4-path.png)

**Explicação:** O PATH é a lista de diretórios onde o Linux procura os programas quando eu digito um comando, e os diretórios são separados por dois-pontos (:). O primeiro diretório é o /usr/local/sbin, então é nele que o sistema procura primeiro, depois no /usr/local/bin, /usr/sbin, /usr/bin e assim por diante. No final aparecem vários caminhos começando com /mnt/c/, que são pastas do Windows (como o VS Code e o Python) que o WSL adiciona automaticamente.

### 1.5 · `ls -la ~`

```text
total 76
drwxr-x--- 12 joycencarvalho joycencarvalho 4096 Dec  8 22:23 .
drwxr-xr-x  3 root           root           4096 Sep 20 16:11 ..
-rw-------  1 joycencarvalho joycencarvalho 6494 Dec  6 22:26 .bash_history
-rw-r--r--  1 joycencarvalho joycencarvalho  220 Sep 20 16:11 .bash_logout
-rw-r--r--  1 joycencarvalho joycencarvalho 3771 Sep 20 16:11 .bashrc
drwxr-x---  4 joycencarvalho joycencarvalho 4096 Sep 20 16:12 .cache
drwxr-x---  3 joycencarvalho joycencarvalho 4096 Sep 20 16:12 .config
-rw-r--r--  1 joycencarvalho joycencarvalho   57 Sep 20 16:42 .gitconfig
-rw-------  1 joycencarvalho joycencarvalho   20 Dec  8 22:23 .lesshst
drwx------  3 joycencarvalho joycencarvalho 4096 Nov 11 21:38 .local
-rw-rw-r--  1 joycencarvalho joycencarvalho    0 Dec  8 22:10 .motd_shown
-rw-r--r--  1 joycencarvalho joycencarvalho  807 Sep 20 16:11 .profile
drwx------  2 joycencarvalho joycencarvalho 4096 Sep 20 17:10 .ssh
drwxr-xr-x  3 joycencarvalho joycencarvalho 4096 Sep 20 16:43 tf-05
drwxr-xr-x  4 joycencarvalho joycencarvalho 4096 Oct 21 22:32 tf-08
drwxr-xr-x  4 joycencarvalho joycencarvalho 4096 Oct 27 22:24 tf-09
drwxr-xr-x  4 joycencarvalho joycencarvalho 4096 Nov  3 23:26 tf-10
drwxr-xr-x  4 joycencarvalho joycencarvalho 4096 Nov 30 22:33 tf-11
drwxr-xr-x 22 joycencarvalho joycencarvalho 4096 Dec  8 22:24 unifaat-es-2026
```

![print do ls -la ~](p1-5-ls.png)

**Explicação:** Dois dot files são: .ssh: guarda as chaves SSH que eu uso para conectar no GitHub. A permissão dele é drwx------, só eu acesso. E .bash_history: o histórico dos comandos que eu já digitei no terminal, a permissão dele é -rw-------, ou seja, é um arquivo comum (o primeiro "-") e só eu, que sou a dona, posso ler (r) e alterar (w). O grupo e os outros usuários não têm nenhuma permissão. Em número isso é 600, e faz sentido ser assim porque o histórico pode ter informações que só eu devo ver. 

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

**Explicação:** As linhas Depends são as dependências obrigatórias, sem elas o git não funciona. Três delas são: o libcurl3t64-gnutls, que o git usa para se comunicar pela internet (por exemplo no clone e no push por https), o zlib1g, que compacta e descompacta os arquivos que o git guarda, e o perl, que é uma linguagem usada em alguns comandos do git. O resto da lista mostra pacotes recomendados (Recommends), sugeridos (Suggests) e versões de pacotes que dão conflito com o git (Breaks)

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
joycencarvalho@Dell:~/unifaat-es-2026/tf14-6326057-joyce-nascimento-de-carvalho$ mkdir -p ~/tf14 && cd ~/tf14
joycencarvalho@Dell:~/tf14$ echo 'echo "deploy ok"' > deploy.sh
joycencarvalho@Dell:~/tf14$ ls -l deploy.sh
-rw-r--r-- 1 joycencarvalho joycencarvalho 17 Dec  8 23:35 deploy.sh
joycencarvalho@Dell:~/tf14$ ./deploy.sh
-bash: ./deploy.sh: Permission denied
joycencarvalho@Dell:~/tf14$ chmod u+x deploy.sh
joycencarvalho@Dell:~/tf14$ ls -l deploy.sh
-rwxr--r-- 1 joycencarvalho joycencarvalho 17 Dec  8 23:35 deploy.sh
joycencarvalho@Dell:~/tf14$ ./deploy.sh
deploy ok
joycencarvalho@Dell:~/tf14$ chmod 644 deploy.sh
joycencarvalho@Dell:~/tf14$ ls -l deploy.sh
-rw-r--r-- 1 joycencarvalho joycencarvalho 17 Dec  8 23:35 deploy.sh
joycencarvalho@Dell:~/tf14$ chmod 755 deploy.sh
joycencarvalho@Dell:~/tf14$ ls -l deploy.sh
-rwxr-xr-x 1 joycencarvalho joycencarvalho 17 Dec  8 23:35 deploy.sh
joycencarvalho@Dell:~/tf14$ chmod 600 deploy.sh
joycencarvalho@Dell:~/tf14$ ls -l deploy.sh
-rw------- 1 joycencarvalho joycencarvalho 17 Dec  8 23:35 deploy.sh
```

![print das permissões](p2-permissoes.png)

**Explicação:** Deu Permission denied porque quando eu criei o deploy.sh ele veio com a permissão -rw-r--r-- (644), sem nenhum x, então o Linux não deixou executar. Com o chmod u+x eu dei a permissão de execução só para mim (o u é de user, o dono), e o arquivo ficou -rwxr--r--, aí o script rodou e mostrou "deploy ok".

Depois eu mudei as permissões com números. No 644 (-rw-r--r--) o x saiu de novo: eu leio e escrevo, o grupo e os outros só leem. No 755 (-rwxr-xr-x) todo mundo ganhou o x e pode executar, mas só eu posso alterar. No 600 (-rw-------) o grupo e os outros perderam até o r e ficaram sem nenhuma permissão, só eu leio e escrevo.

O 644 é usado em arquivos comuns, como textos e configurações que outros podem ler. O 755 é para scripts e programas que precisam ser executados. O 600 é para arquivos privados, como chaves e senhas, igual o .bash_history que eu vi na Parte 1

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

```joycencarvalho@Dell:~/unifaat-es-2026/tf14-6326057-joyce-nascimento-de-carvalho$ sudo apt update && sudo apt upgrade -y
(...)
Installing dependencies:
  libllvm22  libz3-4

Summary:
  Upgrading: 185, Installing: 2, Removing: 0, Not Upgrading: 0
133 standard LTS security updates
  Download size: 205 MB
  Space needed: 142 MB / 1024 GB available

Get:1 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 motd-news-config all 14ubuntu6.3 [5286 B]
Get:2 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 libc-gconv-modules-extra amd64 2.43-2ubuntu2.8 [1363 kB]
Get:3 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 libc6 amd64 2.43-2ubuntu2.8 [2105 kB]
(...)
joycencarvalho@Dell:~/unifaat-es-2026/tf14-6326057-joyce-nascimento-de-carvalho$ apt show tree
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
(...)
joycencarvalho@Dell:~/unifaat-es-2026/tf14-6326057-joyce-nascimento-de-carvalho$ apt-cache depends tree
tree
  Depends: libc6
joycencarvalho@Dell:~/unifaat-es-2026/tf14-6326057-joyce-nascimento-de-carvalho$ sudo apt install tree -y
The following package was automatically installed and is no longer required:
  libllvm21
Use 'sudo apt autoremove' to remove it.

Installing:
  tree

Summary:
  Upgrading: 0, Installing: 1, Removing: 0, Not Upgrading: 0
  Download size: 53.5 kB
  Space needed: 125 kB / 1024 GB available

Get:1 http://archive.ubuntu.com/ubuntu resolute/universe amd64 tree amd64 2.3.1-1 [53.5 kB]
Fetched 53.5 kB in 1s (83.2 kB/s)
(...)
Unpacking tree (2.3.1-1) ...
Setting up tree (2.3.1-1) ...
Processing triggers for man-db (2.13.1-1build1) ...
joycencarvalho@Dell:~/unifaat-es-2026/tf14-6326057-joyce-nascimento-de-carvalho$ which tree
/usr/bin/tree
joycencarvalho@Dell:~/unifaat-es-2026/tf14-6326057-joyce-nascimento-de-carvalho$ tree --version
tree v2.3.1 © 1996 - 2026 by Steve Baker, Thomas Moore, Francesc Rocher, Florian Sesser, Kyosuke Tokoro
joycencarvalho@Dell:~/unifaat-es-2026/tf14-6326057-joyce-nascimento-de-carvalho$ sudo apt remove tree -y
The following package was automatically installed and is no longer required:
  libllvm21
Use 'sudo apt autoremove' to remove it.

REMOVING:
  tree

Summary:
  Upgrading: 0, Installing: 0, Removing: 1, Not Upgrading: 0
  Freed space: 125 kB

(Reading database ... 36044 files and directories currently installed.)
Removing tree (2.3.1-1) ...
Processing triggers for man-db (2.13.1-1build1) ...
joycencarvalho@Dell:~/unifaat-es-2026/tf14-6326057-joyce-nascimento-de-carvalho$ which tree
joycencarvalho@Dell:~/unifaat-es-2026/tf14-6326057-joyce-nascimento-de-carvalho$
```

![print do apt](p3-apt.png)

**Explicação:** O apt update só atualiza o catálogo, ou seja, a lista de pacotes e versões disponíveis nos repositórios, sem instalar nada. Já o apt upgrade é o que realmente baixa e instala as versões novas dos programas que eu já tenho. No meu caso ele atualizou 185 pacotes e instalou 2 dependências novas.

Pelo apt show tree e pelo apt-cache depends tree dá pra ver que o tree só depende de um pacote, o libc6 (versão 2.38 ou maior), que é a biblioteca básica do C que quase todo programa do Linux usa. Como o libc6 já estava instalado, o apt instalou só o tree.

Depois de instalar, o which tree mostrou que o binário ficou em /usr/bin/tree. Depois do apt remove, rodei o which tree de novo e ele não mostrou nada, porque o programa foi removido e não existe mais no /usr/bin. O apt também mostrou que liberou 125 kB de espaço.
