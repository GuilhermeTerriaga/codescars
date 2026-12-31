- Descubra qual é o sistema operacional do seu computador e do seu celular, com versão. Escreva os dois. Se você não sabe onde olhar, procura — dev se vira, lembra?
Ubuntu 26.04.01 LTS, Android 16.

- Liste 4 coisas que o seu sistema operacional faz por você todo dia sem você perceber. Uma delas pode ser uma entrada do teclado: descreva o evento e como o SO ajuda o aplicativo a recebê-lo, sem presumir prioridade nem atendimento imediato. Nada de copiar da teoria: pensa no seu uso real.
1. Gestão de IO, qualquer programa que precise de IO, resvala no OS para orquestrar o acesso a tais recursos; desde o caso do teclado com pino de interrupção, que pede por prioridade ao OS via driver até o uso da tela, mouse, som e etc.
2. Gestão de recursos, todo programa precisa de ao menos três coisas para funcionar. Processador, memória e IO; IO já citei no começo, os outros dois também são gerenciados pelo OS. Então, supondo que tenho apenas 3 programas rodando + OS, o OS vai particionar a memória principal, vai garantir tempo de processador para os programas e gerenciar o uso do IO de forma a resolver concorrências entre eles. Ele faz isso, por exemplo fazendo context switch entre os processos de x ou y programa.
3. Viabiliza a conversa com o hardware através do kernel + drivers, no caso do linux, todos os drivers estão dentro do kernel, geralmente.
4. Gerencia o uso de disco (que também faz parte dos recursos da máquina), em geral gerencia escrita e leitura concomitante ou concorrente ao disco, quando possível, separa paginações, orquestra o filesystem, gerencia o swap e etc.

Escreva, com suas palavras, por que o navegador não é o sistema operacional. Duas frases, sem enrolar.
O navegador não é OS pois ele (apesar de ter uma VM que roda JS e WebAssembly) não gerencia a comunicação com um hardware, ele no fim das contas pede permissão ao OS da máquina por tempo de CPU, memória e etc.

Abra o gerenciador de tarefas (ou monitor de atividade) e anote 5 processos rodando agora que você nem sabia que existiam. Não mata nenhum, seu curioso. Só observa.
Kitty, Neovim, Browser, GnomeShell, docker.
