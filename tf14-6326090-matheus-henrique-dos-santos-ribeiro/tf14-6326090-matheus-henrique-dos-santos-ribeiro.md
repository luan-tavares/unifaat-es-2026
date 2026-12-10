# TF 14 · Linux Básico

Nome: Matheus Henrique dos Santos Ribeiro
RA: 6326090
GitHub: https://github.com/MatheusHsr1760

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
Linux Kylo-Ren 6.18.33.2-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Thu Jun 18 21:54:43 UTC 2026 x86_64 GNU/Linux
```

![print do uname -a](p1-1-uname.png)

**Explicação:** O kernel em uso é o Linux na versão `6.18.33.2-microsoft-standard-WSL2` (o kernel Linux compilado pela Microsoft para o WSL2, em arquitetura `x86_64`), e o nome da máquina (hostname) exibido logo em seguida é `Kylo-Ren`.

### 1.2 · `id`

```text
$ id
uid=1000(matheushsr1760) gid=1000(matheushsr1760) groups=1000(matheushsr1760),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users)
```

![print do id](p1-2-id.png)

**Explicação:** O meu usuário atual é `matheushsr1760` (UID 1000) e faço parte dos grupos `matheushsr1760`, `adm`, `cdrom`, `sudo`, `dip`, `plugdev` e `users`. Pertencer ao grupo `sudo` permite executar comandos pontuais com privilégios de administrador (`root`) usando `sudo` na frente — como instalar pacotes ou alterar arquivos do sistema — sem precisar trabalhar o tempo inteiro como `root`.

### 1.3 · `which git curl unzip`

```text
$ which git curl unzip
/usr/bin/git
/usr/bin/curl
```

![print do which git curl unzip](p1-3-which.png)

**Explicação:** Os binários do `git` e do `curl` estão instalados no diretório `/usr/bin` (`/usr/bin/git` e `/usr/bin/curl`), que é onde o gerenciador de pacotes costuma colocar programas comuns do sistema. O `unzip` não retornou nenhum caminho, o que significa que esse executável não está instalado nesta máquina (ou não existe nos diretórios do `PATH`); para instalá-lo, basta rodar `sudo apt update && sudo apt install unzip -y`.

### 1.4 · `echo $PATH`

```text
$ echo $PATH
/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/usr/lib/wsl/lib:/mnt/c/Users/mathe/.gemini/antigravity/bin:/mnt/c/WINDOWS/system32:/mnt/c/WINDOWS:/mnt/c/WINDOWS/System32/Wbem:/mnt/c/WINDOWS/System32/WindowsPowerShell/v1.0/:/mnt/c/WINDOWS/System32/OpenSSH/:/mnt/c/Program Files/NVIDIA Corporation/NVIDIA App/NvDLISR:/mnt/c/Program Files/dotnet/:/mnt/c/Program Files (x86)/NVIDIA Corporation/PhysX/Common:/mnt/c/Program Files/nodejs/:/mnt/c/Program Files/Git/cmd:/mnt/c/Users/mathe/.local/bin:/mnt/c/Users/mathe/AppData/Local/Microsoft/WindowsApps:/mnt/c/Users/mathe/AppData/Local/Programs/Microsoft VS Code/bin:/mnt/c/Users/mathe/AppData/Local/Python/bin:/mnt/c/Users/mathe/AppData/Local/Programs/Kiro/bin:/mnt/c/Users/mathe/AppData/Local/Programs/Antigravity IDE/bin:/mnt/c/Users/mathe/AppData/Roaming/npm:/snap/bin
```

![print do echo $PATH](p1-4-path.png)

**Explicação:** Há 28 diretórios listados na variável `PATH` (incluindo diretórios nativos do Linux e caminhos do Windows montados em `/mnt/c`), sendo `/usr/local/sbin` o primeiro da lista. A ordem importa porque o shell percorre esses diretórios sequencialmente da esquerda para a direita e executa o primeiro binário encontrado com o nome digitado; assim, um programa em um diretório anterior tem prioridade sobre outro de mesmo nome que apareça depois (por exemplo, o `git` em `/usr/bin` é encontrado antes do Git do Windows em `/mnt/c/...`).

### 1.5 · `ls -la ~`

```text
$ ls -la ~
total 56
drwxr-x--- 6 matheushsr1760 matheushsr1760 4096 Dec  1 19:56 .
drwxr-xr-x 3 root           root           4096 Aug 26 19:18 ..
-rw------- 1 matheushsr1760 matheushsr1760 5922 Dec 10 11:18 .bash_history
-rw-r--r-- 1 matheushsr1760 matheushsr1760  220 Aug 26 19:18 .bash_logout
-rw-r--r-- 1 matheushsr1760 matheushsr1760 3771 Aug 26 19:18 .bashrc
drwxr-x--- 4 matheushsr1760 matheushsr1760 4096 Aug 26 19:18 .cache
drwxr-x--- 3 matheushsr1760 matheushsr1760 4096 Aug 26 19:18 .config
-rw------- 1 matheushsr1760 matheushsr1760   75 Oct 14 21:12 .git-credentials
-rw-r--r-- 1 matheushsr1760 matheushsr1760  107 Oct 14 21:00 .gitconfig
-rw------- 1 matheushsr1760 matheushsr1760   20 Sep  9 20:58 .lesshst
-rw-rw-r-- 1 matheushsr1760 matheushsr1760    0 Dec 10 11:10 .motd_shown
-rw-r--r-- 1 matheushsr1760 matheushsr1760  807 Aug 26 19:18 .profile
drwx------ 2 matheushsr1760 matheushsr1760 4096 Oct 28 20:01 .ssh
-rw-r--r-- 1 matheushsr1760 matheushsr1760    0 Nov  4 20:12 saida-nova.txt
drwxr-xr-x 2 matheushsr1760 matheushsr1760 4096 Dec  1 19:56 tf14
```

![print do ls -la ~](p1-5-ls.png)

**Explicação:** Entre os itens ocultos da pasta pessoal, o `.bashrc` guarda as configurações do terminal Bash (como prompt, aliases e cores) e é carregado sempre que uma nova sessão do shell é aberta, enquanto a pasta `.ssh` armazena as chaves SSH utilizadas para autenticação segura com serviços como o GitHub e servidores remotos. Lendo as permissões do arquivo `.bashrc` (`-rw-r--r--`), o primeiro `-` indica que é um arquivo comum; o primeiro trio `rw-` mostra que o dono (`matheushsr1760`) pode ler e escrever, mas não executar; o segundo trio `r--` mostra que o grupo (`matheushsr1760`) pode apenas ler; e o último trio `r--` indica que os demais usuários também têm somente permissão de leitura.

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

**Explicação:** Três dependências diretas do `git` são a `libc6` (biblioteca padrão da linguagem C com funções essenciais usadas por quase todos os binários Linux), a `libcurl3t64-gnutls` (responsável pela comunicação via HTTP/HTTPS com repositórios remotos como o GitHub) e a `zlib1g` (biblioteca de compressão usada pelo Git para compactar objetos e transferências). O gerenciador de pacotes baixa e instala toda essa árvore de dependências automaticamente para garantir que o programa tenha todas as bibliotecas nas versões compatíveis e na ordem certa, evitando erros manuais e facilitando atualizações ou remoções futuras.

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
-rw------- 1 matheushsr1760 matheushsr1760 17 Dec 10 11:48 deploy.sh
$ ./deploy.sh
-bash: ./deploy.sh: Permission denied
$ chmod u+x deploy.sh
$ ls -l deploy.sh
-rwx------ 1 matheushsr1760 matheushsr1760 17 Dec 10 11:48 deploy.sh
$ ./deploy.sh
deploy ok
$ chmod 644 deploy.sh
$ ls -l deploy.sh
-rw-r--r-- 1 matheushsr1760 matheushsr1760 17 Dec 10 11:48 deploy.sh
$ chmod 755 deploy.sh
$ ls -l deploy.sh
-rwxr-xr-x 1 matheushsr1760 matheushsr1760 17 Dec 10 11:48 deploy.sh
$ chmod 600 deploy.sh
$ ls -l deploy.sh
-rw------- 1 matheushsr1760 matheushsr1760 17 Dec 10 11:48 deploy.sh
```

![print das permissões](p2-permissoes.png)

**Explicação:** O primeiro `./deploy.sh` retornou `Permission denied` porque o arquivo não possuía permissão de execução (`-rw-------`), e o kernel impede que um arquivo sem o bit `x` seja executado diretamente. Ao aplicar `chmod u+x deploy.sh`, a permissão do dono mudou de `rw-` para `rwx` (`-rwx------`), adicionando o `x` de execução para o proprietário e permitindo que `./deploy.sh` exibisse `deploy ok`. Na forma numérica, `644` (`-rw-r--r--`) dá leitura e escrita ao dono e somente leitura para grupo e outros, sendo o padrão para arquivos comuns de texto ou configuração pública; `755` (`-rwxr-xr-x`) dá leitura, escrita e execução ao dono e leitura e execução para grupo e outros, sendo usado em scripts executáveis e diretórios; já `600` (`-rw-------`) libera leitura e escrita exclusivamente para o dono e bloqueia completamente grupo e outros, sendo usado em arquivos confidenciais. A chave SSH privada exige permissão `600` por segurança: se outro usuário da máquina pudesse lê-la, conseguiria se passar por você em servidores e repositórios, e por isso o próprio cliente SSH recusa usar a chave quando as permissões estão abertas demais.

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
Get:2 http://security.ubuntu.com/ubuntu resolute-security InRelease [137 kB]
Get:3 http://archive.ubuntu.com/ubuntu resolute-updates InRelease [137 kB]
Get:4 http://security.ubuntu.com/ubuntu resolute-security/main amd64 Packages [828 kB]
Get:5 http://archive.ubuntu.com/ubuntu resolute-backports InRelease [137 kB]
Get:6 http://archive.ubuntu.com/ubuntu resolute-updates/main amd64 Packages [988 kB]
Get:7 http://security.ubuntu.com/ubuntu resolute-security/main Translation-en [181 kB]
Get:8 http://security.ubuntu.com/ubuntu resolute-security/main amd64 Components [46.7 kB]
Get:9 http://security.ubuntu.com/ubuntu resolute-security/universe amd64 Packages [286 kB]
Get:10 http://security.ubuntu.com/ubuntu resolute-security/universe Translation-en [103 kB]
(...)
Fetched 5801 kB in 3s (1747 kB/s)
192 packages can be upgraded. Run 'apt list --upgradable' to see them.
(...)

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
```

![print do apt](p3-apt.png)

**Explicação:** O comando `apt update` apenas atualiza o índice local com a lista das versões e hashes mais recentes disponíveis nos repositórios, sem modificar nenhum programa instalado, enquanto o `apt upgrade` baixa e instala efetivamente as versões novas dos pacotes já presentes na máquina usando esse índice; a ordem importa porque, sem rodar `update` antes, o `apt` consulta um catálogo desatualizado e pode deixar de enxergar atualizações ou falhar ao baixar pacotes antigos. Segundo o `apt-cache depends tree`, o `tree` depende diretamente da biblioteca `libc6`. Após a instalação, o binário do `tree` foi instalado em `/usr/bin/tree` (como mostrado pelo primeiro `which tree`). Depois de rodar `sudo apt remove tree -y`, o segundo `which tree` não retornou nenhuma saída porque o executável foi removido do sistema e não existe mais nos diretórios do `PATH`.
