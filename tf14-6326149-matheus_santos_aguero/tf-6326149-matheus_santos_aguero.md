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
Linux DellMatheus 6.18.33.2-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Thu Jun 18 21:54:43 UTC 2026 x86_64 GNU/Linux
```

![print do uname -a](p1-1-uname.png)

**Explicação:** *kernel em uso:* 6.18.33.2-microsoft-standard-WSL2; *nome da maquina:* DellMatheus.

### 1.2 · `id`

```text
uid=1000(mathe) gid=1000(mathe) groups=1000(mathe),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users)
```

![print do id](p1-2-id.png)

**Explicação:** *usuario:* mathe, identificado pelo UID 1000
*grupos* primario: mathe; demais: adm, cdrom, **sudo:** permite executar comandos com privilegios administrativos, dip, plugdev, users.

### 1.3 · `which git curl unzip`

```text
/usr/bin/git
/usr/bin/curl
/usr/bin/unzip
```

![print do which git curl unzip](p1-3-which.png)

**Explicação:** Os binários git, curl e unzip estão localizados no diretório /usr/bin/. Caso algum deles não apareça, significa que o executável não foi encontrado nos diretórios definidos na variável de ambiente PATH, podendo não estar instalado ou não estar devidamente configurado. Caso não esteja instalado, é possível instalá-lo por meio do gerenciador de pacotes APT, utilizando o comando sudo apt install nome-do-pacote.

### 1.4 · `echo $PATH`

```text
/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/usr/lib/wsl/lib:/mnt/c/Program Files/PowerShell/7:/mnt/c/Program Files/Common Files/Oracle/Java/javapath:/mnt/c/Program Files (x86)/Intel/Intel(R) Management Engine Components/iCLS/:/mnt/c/Program Files/Intel/Intel(R) Management Engine Components/iCLS/:/mnt/c/Windows/system32:/mnt/c/Windows:/mnt/c/Windows/System32/Wbem:/mnt/c/Windows/System32/WindowsPowerShell/v1.0/:/mnt/c/Windows/System32/OpenSSH/:/mnt/c/Program Files (x86)/Intel/Intel(R) Management Engine Components/DAL:/mnt/c/Program Files/Intel/Intel(R) Management Engine Components/DAL:/mnt/c/Program Files (x86)/Intel/Intel(R) Management Engine Components/IPT:/mnt/c/Program Files/Intel/Intel(R) Management Engine Components/IPT:/mnt/c/Program Files (x86)/NVIDIA Corporation/PhysX/Common:/mnt/c/WINDOWS/system32:/mnt/c/WINDOWS:/mnt/c/WINDOWS/System32/Wbem:/mnt/c/WINDOWS/System32/WindowsPowerShell/v1.0/:/mnt/c/WINDOWS/System32/OpenSSH/:/mnt/c/Program Files/nodejs/:/mnt/c/Program Files/dotnet/:/mnt/c/Windows/Microsoft.NET/Framework64/v4.0.30319:/mnt/c/Program Files/Git/cmd:/mnt/c/ProgramData/ComposerSetup/bin:/mnt/c/Program Files/PowerShell/7/:/mnt/c/Users/mathe/AppData/Local/Programs/Python/Python312/Scripts/:/mnt/c/Users/mathe/AppData/Local/Programs/Python/Python312/:/mnt/c/Users/mathe/AppData/Local/Programs/Python/Launcher/:/mnt/c/Users/mathe/AppData/Local/Microsoft/WindowsApps:/mnt/c/Users/mathe/AppData/Roaming/npm:/mnt/c/Users/mathe/AppData/Local/Programs/Microsoft VS Code/bin:/mnt/c/Program Files/MySQL/MySQL Server 8.0/bin:/mnt/c/Users/mathe/.dotnet/tools:/mnt/c/xampp/php:/mnt/c/Users/mathe/AppData/Roaming/Composer/vendor/bin:/mnt/c/msys64/mingw64/bin:/mnt/c/Users/mathe/AppData/Local/GitHubDesktop/bin:/mnt/c/Users/mathe/AppData/Local/Programs/Microsoft VS Code/bin/copilot-shim:/mnt/c/Users/mathe/AppData/Roaming/Code/User/globalStorage/github.copilot-chat/debugCommand:/mnt/c/Users/mathe/AppData/Local/Programs/Microsoft VS Code/bin/copilot-shim:/snap/bin
```

![print do echo $PATH](p1-4-path.png)

**Explicação:** O PATH possui 49 entradas de diretórios, sendo /usr/local/sbin o primeiro. A ordem importa porque o sistema procura os executáveis sequencialmente, da esquerda para a direita, utilizando o primeiro executável correspondente que encontrar. Dessa forma, a ordem determina qual versão de um programa será executada caso existam múltiplas versões em diferentes diretórios.  

### 1.5 · `ls -la ~`

```text
total 56
drwxr-x--- 7 mathe mathe 4096 Nov 29 21:51 .
drwxr-xr-x 3 root  root  4096 Aug 26 21:05 ..
-rw------- 1 mathe mathe 6992 Nov 29 19:32 .bash_history
-rw-r--r-- 1 mathe mathe  220 Aug 26 21:05 .bash_logout
-rw-r--r-- 1 mathe mathe 3771 Aug 26 21:05 .bashrc
drwxr-x--- 4 mathe mathe 4096 Aug 26 21:06 .cache
drwxr-x--- 3 mathe mathe 4096 Aug 26 21:06 .config
-rw-r--r-- 1 mathe mathe   71 Sep  9 20:36 .gitconfig
drwxr-xr-x 2 mathe mathe 4096 Aug 26 21:06 .landscape
-rw------- 1 mathe mathe   20 Nov 29 21:51 .lesshst
drwx------ 3 mathe mathe 4096 Nov  2 19:55 .local
-rw-rw-r-- 1 mathe mathe    0 Nov 29 19:29 .motd_shown
-rw-r--r-- 1 mathe mathe  807 Aug 26 21:05 .profile
-rw-r--r-- 1 mathe mathe    0 Oct  7 19:42 .python_history
drwx------ 2 mathe mathe 4096 Nov 29 20:51 .ssh
```

![print do ls -la ~](p1-5-ls.png)

**Explicação:** O arquivo .bashrc armazena configurações e personalizações do interpretador de comandos Bash, enquanto o diretório .ssh armazena chaves e configurações utilizadas nas conexões SSH.

O diretório .ssh possui as permissões drwx------, sendo d a identificação de um diretório, rwx as permissões de leitura, escrita e acesso concedidas ao proprietário (mathe), e ------ a ausência de permissões para o grupo e os demais usuários. Essa configuração contribui para a proteção das credenciais SSH.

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

**Explicação:** Três dependências do Git são libc6, responsável por fornecer funções fundamentais da linguagem C; libcurl3t64-gnutls, responsável pela comunicação com servidores remotos via HTTP e HTTPS; e zlib1g, responsável pela compactação e descompactação de dados. O gerenciador de pacotes instala automaticamente as dependências necessárias para garantir o funcionamento adequado do software, evitar incompatibilidades e dispensar a instalação manual de cada pacote.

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
-rw-r--r-- 1 mathe mathe 17 Nov 29 22:18 deploy.sh
bash: ./deploy.sh: Permission denied
-rwxr--r-- 1 mathe mathe 17 Nov 29 22:18 deploy.sh
deploy ok
-rw-r--r-- 1 mathe mathe 17 Nov 29 22:18 deploy.sh
-rwxr-xr-x 1 mathe mathe 17 Nov 29 22:18 deploy.sh
-rw------- 1 mathe mathe 17 Nov 29 22:18 deploy.sh
```

![print das permissões](p2-permissoes.png)

**Explicação:** (1) por que o primeiro `./deploy.sh` deu `Permission denied`? (2) o que o `chmod u+x`
mudou, em letras, no `ls -l`? (3) leia as permissões de `644`, `755` e `600` (dono, grupo e outros) e
diga **quando** se usa cada uma. (4) por que a chave SSH privada exige `600`?)

1. O primeiro comando ./deploy.sh retornou Permission denied porque o arquivo não possuía permissão de execução (x), apenas permissões de leitura e escrita para o proprietário e de leitura para o grupo e os demais usuários.

2. O comando chmod u+x deploy.sh adicionou a permissão de execução ao proprietário do arquivo, alterando suas permissões de -rw-r--r-- para -rwxr--r--. As permissões do grupo e dos demais usuários permaneceram inalteradas.

3. A permissão 644 concede leitura e escrita ao proprietário e somente leitura ao grupo e aos demais usuários, sendo utilizada em arquivos comuns, como documentos e códigos-fonte. A permissão 755 concede leitura, escrita e execução ao proprietário, e leitura e execução ao grupo e aos demais usuários, sendo utilizada em programas executáveis, scripts e diretórios. A permissão 600 concede somente leitura e escrita ao proprietário, sem conceder nenhuma permissão ao grupo ou aos demais usuários, sendo utilizada em arquivos confidenciais.

4. A chave SSH privada utiliza a permissão 600 por questões de segurança, impedindo que outros usuários tenham acesso à credencial e possam utilizá-la para se autenticar indevidamente em servidores ou serviços. O cliente SSH pode recusar chaves privadas que possuam permissões excessivamente abertas. A permissão 400 também é válida, pois restringe o acesso exclusivamente ao proprietário.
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
(cole aqui a saída dos comandos acima, na ordem)
```

![print do apt](p3-apt.png)

**Explicação:** (1) qual é a diferença entre `apt update` e `apt upgrade`, e por que a ordem importa?
(2) do que o `tree` depende, segundo o `apt-cache depends`? (3) em que diretório o binário foi
instalado? (4) o que mudou no segundo `which tree`, depois do `remove`?)
