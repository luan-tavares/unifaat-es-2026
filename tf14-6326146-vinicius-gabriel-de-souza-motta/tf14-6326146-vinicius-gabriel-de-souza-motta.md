# TF 14 · Linux Básico

Nome: Vinicius Gabriel de Souza Motta
RA: 6326146
GitHub: https://github.com/ViniciusGMotta

> Rode tudo no **terminal do WSL (Ubuntu)**, no seu computador. Em cada item, cole o **comando** e a
> **saída** num bloco de código, **tire o print** (com o seu usuário e o prompt visíveis) e salve com o nome
> indicado **neste diretório**, e escreva a explicação em texto corrido, com as suas palavras. Apague
> as linhas entre parênteses ao responder. Não cole conteúdo de chaves SSH nem senhas.

---

## Parte 1 · Diário de terminal

Rode cada comando, cole a saída e explique o que ela mostra.

### 1.1 · `uname -a`

```text
Linux DESKTOP-3UP9P35 6.18.33.2-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Thu Jun 18 21:54:43 UTC 2026 x86_64 GNU/Linux
```

![print do uname -a](p1-1-uname.png)

**Explicação:** O kernel em uso é o Linux, versão 6.18.33.2, feito pela Microsoft pro WSL2. A arquitetura é x86_64 (64 bits). O nome da máquina é DESKTOP-3UP9P35, que aparece logo depois da palavra Linux e é o mesmo nome do meu Windows.

### 1.2 · `id`

```text
uid=1000(vinicius) gid=1000(vinicius) groups=1000(vinicius),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users)
```

![print do id](p1-2-id.png)

**Explicação:** Meu usuário é o vinicius, com UID 1000, e o meu grupo principal também se chama vinicius (GID 1000). Além dele, estou nos grupos adm, cdrom, sudo, dip, plugdev e users. O grupo sudo permite que eu rode comandos como administrador (root), usando o sudo na frente do comando e a minha própria senha, sem precisar entrar direto na conta root.

### 1.3 · `which git curl unzip`

```text
/usr/bin/git
/usr/bin/curl
```

![print do which git curl unzip](p1-3-which.png)

**Explicação:** O git e o curl estão instalados no diretório /usr/bin (/usr/bin/git e /usr/bin/curl). O unzip não apareceu na saída, o que significa que ele não está instalado na minha máquina, porque o which procurou nos diretórios do PATH e não encontrou. Pra instalar, basta rodar sudo apt update && sudo apt install unzip -y.

### 1.4 · `echo $PATH`

```text
/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/usr/lib/wsl/lib:/mnt/c/Windows/system32:/mnt/c/Windows:/mnt/c/Windows/System32/Wbem:/mnt/c/Windows/System32/WindowsPowerShell/v1.0/:/mnt/c/Windows/System32/OpenSSH/:/mnt/c/Program Files/dotnet/:/mnt/c/Program Files/nodejs/:/mnt/c/ProgramData/UNIVALI/Portugol Studio:/mnt/c/Program Files/Git/cmd:/mnt/c/Users/vinicius/AppData/Local/Programs/Python/Launcher/:/mnt/c/Users/vinicius/anaconda3:/mnt/c/Users/vinicius/anaconda3/Library/mingw-w64/bin:/mnt/c/Users/vinicius/anaconda3/Library/usr/bin:/mnt/c/Users/vinicius/anaconda3/Library/bin:/mnt/c/Users/vinicius/anaconda3/Scripts:/mnt/c/Users/vinicius/AppData/Local/Microsoft/WindowsApps:/mnt/c/Users/vinicius/AppData/Local/Programs/Microsoft VS Code/bin:/mnt/c/Users/vinicius/AppData/Roaming/npm:/mnt/c/Users/vinicius/AppData/Local/Programs/Kiro/bin:/mnt/c/Users/vinicius/AppData/Local/Programs/Microsoft VS Code/bin/copilot-shim:/snap/bin
```

![print do echo $PATH](p1-4-path.png)

**Explicação:** O meu PATH tem 30 diretórios, separados por dois-pontos (:). O primeiro da lista é o /usr/local/sbin. Os primeiros são pastas do Linux, como /usr/bin e /bin, e depois vêm vários do Windows, que começam com /mnt/c, porque o WSL coloca o disco C: no PATH. A ordem importa porque, quando eu digito um comando sem o caminho completo, o shell procura da esquerda pra direita e roda o primeiro que encontrar. Então, se o mesmo programa existir em duas pastas, vale o que estiver mais à esquerda.

### 1.5 · `ls -la ~`

```text
total 56
drwxr-x--- 7 vinicius vinicius 4096 Dec  7 17:32 .
drwxr-xr-x 3 root     root     4096 Aug 26 19:48 ..
-rw------- 1 vinicius vinicius 7650 Nov 24 20:31 .bash_history
-rw-r--r-- 1 vinicius vinicius  220 Aug 26 19:48 .bash_logout
-rw-r--r-- 1 vinicius vinicius 3771 Aug 26 19:48 .bashrc
drwxr-x--- 4 vinicius vinicius 4096 Aug 26 19:51 .cache
drwxr-x--- 3 vinicius vinicius 4096 Aug 26 19:51 .config
-rw-r--r-- 1 vinicius vinicius   60 Sep  9 20:43 .gitconfig
drwxr-xr-x 2 vinicius vinicius 4096 Nov 14 18:31 .landscape
-rw------- 1 vinicius vinicius   20 Dec  7 17:32 .lesshst
drwx------ 3 vinicius vinicius 4096 Sep  9 20:43 .local
-rw-rw-r-- 1 vinicius vinicius    0 Dec  7 17:28 .motd_shown
-rw-r--r-- 1 vinicius vinicius  807 Aug 26 19:48 .profile
drwx------ 2 vinicius vinicius 4096 Oct 11 21:05 .ssh
```

![print do ls -la ~](p1-5-ls.png)

**Explicação:** O .bashrc guarda as configurações do terminal Bash, como atalhos (aliases) e variáveis, e é lido toda vez que abro um terminal. O .ssh é a pasta onde ficam as minhas chaves SSH, usadas pra me autenticar no GitHub. Lendo as permissões do .bashrc (-rw-r--r--): o primeiro caractere (-) mostra que é um arquivo comum; o dono (rw-) pode ler e escrever; o grupo (r--) só pode ler; e os outros (r--) também só podem ler.

### 1.6 · `apt-cache depends git`

```text
vinicius@DESKTOP-3UP9P35:/mnt/c/Users/vinicius/Documents/unifaat-es-2026/tf14-6326146-vinicius-gabriel-de-souza-motta$ apt-cache depends git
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
  (...)
  Suggests: git-svn
```

![print do apt-cache depends git](p1-6-apt-depends.png)

**Explicação:** O git depende de vários pacotes. Três deles são: o libc6, que é a biblioteca C padrão usada por quase todos os programas do Linux; o libcurl3t64-gnutls, que permite ao git se comunicar pela internet com HTTP e HTTPS, como num clone ou push; e o zlib1g, que faz a compressão de dados, usada pra guardar os arquivos do repositório compactados. O gerenciador de pacotes traz todas as dependências de uma vez porque o git não funciona sem elas, então o apt resolve isso sozinho e eu não preciso descobrir e instalar uma por uma.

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
vinicius@DESKTOP-3UP9P35:~/tf14$ ls -l deploy.sh
-rw-r--r-- 1 vinicius vinicius 17 Dec  8 18:11 deploy.sh
vinicius@DESKTOP-3UP9P35:~/tf14$ ./deploy.sh
-bash: ./deploy.sh: Permission denied
vinicius@DESKTOP-3UP9P35:~/tf14$ chmod u+x deploy.sh
vinicius@DESKTOP-3UP9P35:~/tf14$ ls -l deploy.sh
-rwxr--r-- 1 vinicius vinicius 17 Dec  8 18:11 deploy.sh
vinicius@DESKTOP-3UP9P35:~/tf14$ ./deploy.sh
deploy ok
vinicius@DESKTOP-3UP9P35:~/tf14$ chmod 644 deploy.sh
vinicius@DESKTOP-3UP9P35:~/tf14$ ls -l deploy.sh
-rw-r--r-- 1 vinicius vinicius 17 Dec  8 18:11 deploy.sh
vinicius@DESKTOP-3UP9P35:~/tf14$ chmod 755 deploy.sh
vinicius@DESKTOP-3UP9P35:~/tf14$ ls -l deploy.sh
-rwxr-xr-x 1 vinicius vinicius 17 Dec  8 18:11 deploy.sh
vinicius@DESKTOP-3UP9P35:~/tf14$ chmod 600 deploy.sh
vinicius@DESKTOP-3UP9P35:~/tf14$ ls -l deploy.sh
-rw------- 1 vinicius vinicius 17 Dec  8 18:11 deploy.sh
```

![print das permissões](p2-permissoes.png)

**Explicação:** (1) O primeiro ./deploy.sh deu Permission denied porque o arquivo nasceu com a permissão padrão rw-r--r--, que não tem a letra x (execução). Sem o x, o shell não deixa rodar o arquivo como programa. (2) O chmod u+x deu a permissão de execução só pro dono (u). No ls -l, o -rw-r--r-- virou -rwxr--r--, com o x aparecendo no terceiro caractere, e aí o script rodou e mostrou deploy ok. (3) O 644 (rw-r--r--) deixa o dono ler e escrever e o grupo e os outros só lerem, e é usado em arquivos comuns, como texto, código e configuração. O 755 (rwxr-xr-x) deixa o dono fazer tudo e o grupo e os outros ler e executar, e é usado em scripts, programas e diretórios. O 600 (rw-------) deixa só o dono ler e escrever, e é usado em arquivos sensíveis, como senhas e chaves. (4) A chave SSH privada exige 600 porque ela é a minha identidade: se outros usuários pudessem ler, poderiam se passar por mim, então o SSH recusa usar uma chave com permissão aberta demais.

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
Hit:2 http://security.ubuntu.com/ubuntu resolute-security InRelease
Hit:3 http://archive.ubuntu.com/ubuntu resolute-updates InRelease
Hit:4 http://archive.ubuntu.com/ubuntu resolute-backports InRelease
All packages are up to date.
(...)
Summary:
  Upgrading: 0, Installing: 0, Removing: 0, Not Upgrading: 0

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
(...)
Unpacking tree (2.3.1-1) ...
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
(...)
Removing tree (2.3.1-1) ...

$ which tree
(sem saída: o programa não está mais instalado)
```

![print do apt update e upgrade](p3-apt.png)
![print do apt show](p3-apt-2.png)
![print do install e remove](p3-apt-3.png)
![print do apt-cache depends](p3-apt-4.png)

**Explicação:** (1) O apt update baixa o catálogo, que é a lista de pacotes e versões disponíveis, mas não instala nada. O apt upgrade usa esse catálogo pra atualizar os programas que já estão instalados. A ordem importa porque, sem o update antes, o upgrade usaria um catálogo velho e não enxergaria as versões novas. (2) Segundo o apt-cache depends, o tree depende só do pacote libc6, a biblioteca C padrão do Linux. (3) O binário do tree foi instalado em /usr/bin/tree, como mostrou o which. (4) No segundo which tree, depois do remove, não apareceu nada, porque o programa foi desinstalado e o shell não encontra mais o tree em nenhum diretório do PATH.