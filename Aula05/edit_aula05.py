import re

file_path = '/home/anastaciusx/Documentos/Criacao_Aulas/Unity Curso livre/Aula05/Aula05.html'
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Chunk 1
c1 = """<section id="introducao">
<h1>Aula 05 - Lógica de Programação Aplicada a Jogos: Repetições e Dispositivos de Entrada</h1>
<h2>1. Introdução</h2>
<p>Nesta aula, implementaremos a interatividade permitindo que o jogador controle o jogo. A interatividade ocorre através dos dispositivos de entrada, como o teclado e o mouse. Exploraremos como capturar essas entradas e traduzi-las em ações, focando na movimentação de objetos.</p>
<p>Abordaremos também as estruturas de repetição (loops), que permitem instruir o computador a executar tarefas de forma repetitiva e eficiente, reduzindo o volume de código e expandindo as possibilidades mecânicas dos projetos.</p>
</section>"""
r1 = """<section id="introducao">
<h1>Aula 05 - Lógica de Programação Aplicada a Jogos: Repetições e Dispositivos de Entrada</h1>
<h2>1. Introdução</h2>
<p>A interatividade permite o controle do jogo através dos dispositivos de entrada, como o teclado e o mouse. A captura dessas entradas e a tradução em ações possibilita, por exemplo, a movimentação contínua e precisa de objetos em cena.</p>
<p>As estruturas de repetição (loops) instruem o computador a executar tarefas de forma cíclica e eficiente. A sua aplicação reduz o volume de código escrito e expande as possibilidades mecânicas dos projetos.</p>
</section>"""

# Chunk 2
c2 = """<h2>2. Capturando a Vontade do Jogador: A Classe Input</h2>
<p>A Unity fornece uma classe estática poderosa chamada <code>Input</code>. Esta classe atua como uma ponte entre o hardware do jogador e a lógica do seu jogo. Ela é responsável por sondar (fazer o polling) o estado do teclado, mouse, controles e até toques na tela em dispositivos móveis, a cada quadro (frame) gerado pela engine.</p>
<h3>2.1. O Método Update</h3>
<p>Antes dos comandos da classe <code>Input</code>, vamos relembrar o ciclo de vida dos scripts, focando no método <code>Update()</code>.</p>
<p>O método <code>Update()</code> é chamado uma vez por frame. Se o seu jogo está rodando a 60 frames por segundo (FPS), o método <code>Update()</code> será executado 60 vezes em um único segundo. É exatamente dentro deste método que devemos escutar as entradas do jogador. Se tentarmos ler os inputs no método <code>Start()</code>, o jogo registrará o teclado apenas no exato milissegundo em que o objeto for instanciado, o que não serve para ações contínuas.</p>"""
r2 = """<h2>2. A Classe Input</h2>
<p>A Unity fornece a classe estática <code>Input</code>. Ela atua como ponte entre o hardware e a lógica, realizando o polling do estado do teclado, mouse e controles a cada quadro (frame) renderizado.</p>
<h3>2.1. O Método Update</h3>
<p>O ciclo de vida dos scripts inclui o método <code>Update()</code>, executado uma vez por frame. Se a aplicação opera a 60 frames por segundo (FPS), o método <code>Update()</code> será executado 60 vezes em um segundo. É dentro deste método que as entradas de hardware devem ser monitoradas. A leitura no método <code>Start()</code> registra a ação apenas no instante de instanciação, o que inviabiliza interações mecânicas contínuas.</p>"""

# Chunk 3
c3 = """<h3>Mão na massa: O Rastreador de Eventos</h3>
<p><strong>Objetivo:</strong> Criar um script para entender a cadência dos inputs.</p>
<ol>
<li>Abra a Unity e crie um novo projeto 3D (ou 2D, não afetará este teste).</li>
<li>Crie um novo script C# chamado <code>InputTracker</code>.</li>
<li>Anexe este script à Câmera Principal (Main Camera) para garantir que ele esteja ativo na cena.</li>
<li>Abra o script e modifique o método <code>Update()</code> para verificar e imprimir mensagens no Console (<code>Debug.Log</code>) sob três condições diferentes:
                    <ul>
<li>Quando a tecla "R" for pressionada (apenas no instante do clique).</li>
<li>Enquanto a tecla "F" estiver sendo segurada.</li>
<li>Quando o botão esquerdo do mouse for solto.</li>
</ul>
</li>
</ol>
<p>Execute o jogo, segure a tecla "F" por dois segundos e observe o Console. Quantas mensagens foram geradas? Por que isso acontece e qual o impacto disso no processamento do jogo?</p>"""
r3 = """<h3>Mão na massa: O Rastreador de Eventos</h3>
<p>Construção de um script para mapeamento da cadência dos inputs e impacto no processamento.</p>
<ol>
<li>Crie um novo projeto 3D ou 2D na Unity.</li>
<li>Crie um script C# chamado <code>InputTracker</code> e anexe-o à Câmera Principal (Main Camera).</li>
<li>Modifique o método <code>Update()</code> para verificar e registrar mensagens no Console (<code>Debug.Log</code>) em três cenários:
                    <ul>
<li>Ao pressionar a tecla "R" (instante do clique inicial).</li>
<li>Enquanto a tecla "F" estiver pressionada (contínuo).</li>
<li>Ao soltar o botão esquerdo do mouse.</li>
</ul>
</li>
</ol>
<p>Execute a aplicação e mantenha a tecla "F" pressionada por dois segundos. Analise o fluxo de mensagens no Console e o impacto do registro contínuo na performance e ciclo de processamento da CPU.</p>"""

# Chunk 4
c4 = """<h2>3. Movimentação Contínua e a Variável Eixos (Axes)</h2>
<p>Embora possamos criar movimentação lendo diretamente as teclas W, A, S e D usando <code>Input.GetKey</code>, a Unity oferece uma abstração mais elegante e profissional: os <strong>Axes</strong> (Eixos) do Input Manager.</p>
<h3>3.1. Input.GetAxis</h3>
<p>Em vez de atrelar o código diretamente a teclas físicas (o que dificulta permitir que o jogador reconfigure os controles depois), a Unity cria "Eixos Virtuais". Por padrão, existe um eixo chamado "Horizontal" (mapeado para as setas Esquerda/Direita e as teclas A/D) e um eixo "Vertical" (mapeado para Cima/Baixo e W/S).</p>
<p>Podemos ler o valor desses eixos usando o método <code>Input.GetAxis("NomeDoEixo")</code>.</p>
<p>Este método retorna um valor do tipo <code>float</code> que varia de -1.0 a 1.0:</p>
<ul>
<li>No eixo Horizontal: Pressionar 'A' ou Seta para Esquerda faz o valor ir em direção a -1.0. Pressionar 'D' ou Seta para Direita faz o valor ir em direção a 1.0. Zero significa que nenhuma tecla está sendo pressionada.</li>
<li>No eixo Vertical: Pressionar 'S' vai para -1.0. Pressionar 'W' vai para 1.0.</li>
</ul>
<p>A vantagem do <code>GetAxis</code> é que ele possui suavização automática (smoothing). Se você joga em um controle de videogame (gamepad), o direcional analógico fornecerá valores precisos como 0.5 ou -0.7, dependendo da inclinação do controle, permitindo que o personagem ande ou corra. No teclado, o valor transiciona suavemente de 0 para 1 em uma fração de segundo, simulando inércia. Se você precisa do valor bruto imediato, sem suavização, utiliza-se <code>Input.GetAxisRaw</code>.</p>"""
r4 = """<h2>3. Movimentação Contínua e Eixos (Axes)</h2>
<p>A Unity oferece uma abstração centralizada para entrada direcional: os <strong>Axes</strong> (Eixos) do Input Manager. Essa abordagem é preferível à leitura direta e engessada das teclas (W, A, S, D).</p>
<h3>3.1. Input.GetAxis</h3>
<p>A utilização de "Eixos Virtuais" isola a lógica de hardware físico. O eixo "Horizontal" mapeia, por padrão, setas Esquerda/Direita e teclas A/D. O eixo "Vertical" mapeia setas Cima/Baixo e W/S.</p>
<p>A extração do valor numérico é feita pelo método <code>Input.GetAxis("NomeDoEixo")</code>.</p>
<p>O retorno é um <code>float</code> escalado entre -1.0 e 1.0:</p>
<ul>
<li>Eixo Horizontal: 'A' ou Direcional Esquerdo aproxima o valor de -1.0. 'D' ou Direcional Direito aproxima de 1.0. Valor em repouso é zero.</li>
<li>Eixo Vertical: 'S' ou Direcional Inferior resulta em -1.0. 'W' ou Direcional Superior resulta em 1.0.</li>
</ul>
<p>O método <code>GetAxis</code> aplica suavização automática (smoothing). Dispositivos analógicos retornam valores graduais. Teclados simulam inércia transitando os valores gradativamente. Para capturar o valor absoluto imediato (sem inércia), aplica-se <code>Input.GetAxisRaw</code>.</p>"""

# Chunk 5
c5 = """<h3>3.2. A Importância de Time.deltaTime</h3>
<p>Quando você tenta mover um objeto multiplicando o input por uma velocidade dentro do <code>Update()</code>, você esbarra em um problema crítico de sincronismo de hardware: <strong>a velocidade dependente de frame rate</strong>.</p>
<p>Imagine um computador de alto desempenho que roda seu jogo a 120 FPS. Se você diz "mova 1 metro por frame", o objeto se moverá 120 metros em um segundo. Agora imagine um computador mais modesto que roda a 30 FPS. O mesmo objeto se moverá apenas 30 metros no mesmo segundo. O jogo seria injogável de forma consistente entre máquinas diferentes.</p>
<p>A solução universal para isso é a variável <code>Time.deltaTime</code>.</p>
<p><code>Time.deltaTime</code> é o tempo, em segundos, que levou para o último frame ser renderizado. No computador a 120 FPS, o <code>deltaTime</code> será aproximadamente 0.0083 segundos. No computador a 30 FPS, será cerca de 0.0333 segundos.</p>
<p>Ao multiplicarmos nosso valor de movimento por <code>Time.deltaTime</code>, nós alteramos a instrução de "mova X metros por frame" para "mova X metros por <strong>segundo</strong>".</p>
<ul>
<li>Computador 120 FPS: 120 frames * (1 metro * 0.0083) = Aproximadamente 1 metro por segundo.</li>
<li>Computador 30 FPS: 30 frames * (1 metro * 0.0333) = Aproximadamente 1 metro por segundo.</li>
</ul>
<p>O resultado é um movimento fluído, padronizado e independente da potência da máquina do usuário.</p>
<h3>Mão na massa: O Deslizador</h3>
<p><strong>Objetivo:</strong> Criar um script para mover um cubo usando o Input Manager.</p>
<ol>
<li>Crie um Cubo na sua cena (GameObject &gt; 3D Object &gt; Cube).</li>
<li>Crie um script chamado <code>PlayerMovement</code> e anexe ao Cubo.</li>
<li>Declare uma variável pública (para aparecer no Inspector) do tipo <code>float</code> chamada <code>speed</code> e defina um valor inicial, como 5.0f.</li>
<li>No método <code>Update()</code>, capture os eixos "Horizontal" e "Vertical" em duas variáveis float locais.</li>
<li>Crie um vetor de movimento (<code>Vector3</code>) onde X é o input horizontal, Y é 0 e Z é o input vertical (para jogos 3D vistos de cima).</li>
<li>Aplique a movimentação usando <code>transform.Translate</code>. Lembre-se da fórmula: <code>movimento * velocidade * Time.deltaTime</code>.</li>
</ol>
<p>Teste o jogo com e sem o <code>Time.deltaTime</code> multiplicando a movimentação (talvez você precise diminuir muito o valor de <code>speed</code> para conseguir ver algo sem o deltaTime). Qual é a diferença na suavidade do controle, além da óbvia mudança na velocidade geral?</p>"""

r5 = """<h3>3.2. Sincronismo com Time.deltaTime</h3>
<p>Mover um objeto multiplicando o input por uma velocidade em <code>Update()</code> gera uma <strong>velocidade dependente de frame rate</strong>. Aplicações a 120 FPS moverão o objeto 120 vezes por segundo, enquanto aplicações a 30 FPS moverão o objeto 30 vezes, tornando a mecânica inconsistente em hardwares distintos.</p>
<p>A variável <code>Time.deltaTime</code> resolve o impasse medindo o tempo em segundos entre o frame atual e o anterior. A 120 FPS, o <code>deltaTime</code> atinge aproximadamente 0.0083. A 30 FPS, o valor é de cerca de 0.0333.</p>
<p>Multiplicar o vetor de movimento por <code>Time.deltaTime</code> transpõe a métrica de "unidades por frame" para "unidades por <strong>segundo</strong>".</p>
<ul>
<li>A 120 FPS: 120 iterações * (1 unidade * 0.0083) = ~1 unidade por segundo.</li>
<li>A 30 FPS: 30 iterações * (1 unidade * 0.0333) = ~1 unidade por segundo.</li>
</ul>
<p>Isso padroniza a cinemática do objeto, isolando a performance de software da velocidade mecânica real.</p>
<h3>Mão na massa: O Deslizador</h3>
<p>Desenvolvimento da movimentação vetorial baseada em Eixos.</p>
<ol>
<li>Instancie um Cubo na cena.</li>
<li>Crie um script <code>PlayerMovement</code> e anexe-o ao GameObject.</li>
<li>Declare uma variável pública <code>float speed</code> com valor inicial de 5.0f.</li>
<li>No método <code>Update()</code>, armazene os retornos de <code>Input.GetAxis</code> para "Horizontal" e "Vertical".</li>
<li>Estruture um <code>Vector3</code> utilizando os inputs nos eixos X e Z, mantendo Y em zero.</li>
<li>Altere a posição via <code>transform.Translate</code>. A lógica requer o produto: <code>movimento * velocidade * Time.deltaTime</code>.</li>
</ol>
<p>Avalie o comportamento posicional da geometria com a presença e ausência do multiplicador <code>Time.deltaTime</code> no produto vetorial, para identificar os fatores que tangem a fluidez.</p>"""

# Chunk 6
c6 = """<h2>4. Estruturas de Repetição (Loops)</h2>
<p>Na programação, há frequentemente o requisito de executar a mesma operação, ou operações muito similares, múltiplas vezes consecutivas. Copiar e colar a mesma linha de código repetidas vezes viola o princípio DRY (Don't Repeat Yourself) e torna o código impossível de escalar.</p>
<p>Para resolver isso, utilizamos estruturas de repetição, também conhecidas como <strong>loops</strong>. Os loops executam um bloco de código repetidas vezes até que uma condição de parada seja atendida.</p>"""
r6 = """<h2>4. Estruturas de Repetição (Loops)</h2>
<p>Na engenharia de software, operações sequenciais que repetem a mesma lógica violam o princípio DRY (Don't Repeat Yourself) e comprometem a escalabilidade de sistemas complexos.</p>
<p>As estruturas de repetição (<strong>loops</strong>) processam a reiteração de um bloco de código de forma automática e otimizada até a satisfação de uma condição booleana delimitada.</p>"""

# Chunk 7
c7 = """<h3>4.3. O Laço 'Foreach'</h3>
<p>O <code>foreach</code> (para cada) é especializado em iterar sobre coleções de dados, como Arrays (vetores) ou Listas. Ele elimina a necessidade de gerenciar índices manualmente, visitando cada elemento da coleção sequencialmente até chegar ao final.</p>
<p><strong>Sintaxe básica:</strong></p>
<pre><code class="language-csharp">foreach (Tipo nomeVariavel in colecao)
{
    // Código a ser executado para cada elemento
}</code></pre>
<p>Embora não aprofundaremos em coleções nesta aula especificamente, o <code>foreach</code> é a ferramenta definitiva quando você tem "uma caixa cheia de objetos" e precisa "fazer algo com cada objeto que está na caixa".</p>
<h3>Mão na massa: A Fábrica de Cubos</h3>
<p><strong>Objetivo:</strong> Compreender a automação de tarefas em um único frame utilizando loops.</p>
<p>Nós podemos usar a programação para criar objetos instantes após o jogo começar, em vez de arrastá-los manualmente para a cena. Faremos isso instanciando primitivas.</p>
<ol>
<li>Crie um script chamado <code>CubeSpawner</code>.</li>
<li>Anexe o script a um GameObject vazio na cena.</li>
<li>No método <code>Start()</code> (e não no Update!), escreva um laço <code>for</code> que execute 10 vezes.</li>
<li>Dentro do laço, utilize o comando <code>GameObject.CreatePrimitive(PrimitiveType.Cube);</code></li>
<li>Este comando, contudo, criaria 10 cubos exatamente na mesma posição, sobrepostos. Para resolver isso, guarde o cubo criado em uma variável temporária:<br/><code>GameObject novoCubo = GameObject.CreatePrimitive(PrimitiveType.Cube);</code></li>
<li>Mude a posição deste novo cubo multiplicando o índice do laço (<code>i</code>) por 2.<br/><code>novoCubo.transform.position = new Vector3(i * 2.0f, 0, 0);</code></li>
</ol>
<p>Execute o jogo. Você verá uma linha de 10 cubos. Todo o processo ocorre instantaneamente no primeiro frame. O que aconteceria se você colocasse esse laço de repetição dentro do método <code>Update()</code>? Pense no consumo de memória RAM antes de testar.</p>"""

r7 = """<h3>4.3. O Laço 'Foreach'</h3>
<p>A estrutura <code>foreach</code> é especializada em iterações de coleções de dados, como Arrays ou Listas. O recurso dispensa o gerenciamento explícito de índices, acessando os membros de dados de maneira sequencial rigorosa.</p>
<p><strong>Sintaxe básica:</strong></p>
<pre><code class="language-csharp">foreach (Tipo nomeVariavel in colecao)
{
    // Código a ser executado para cada elemento
}</code></pre>
<p>O laço atua em aplicações onde é obrigatória a varredura linear completa dos objetos agrupados em uma mesma estrutura em memória.</p>
<h3>Mão na massa: A Fábrica de Cubos</h3>
<p>Automação instanciada em um único frame em inicialização de fluxo.</p>
<ol>
<li>Crie o script <code>CubeSpawner</code> e associe a um novo GameObject vazio.</li>
<li>No escopo do método <code>Start()</code>, implemente um laço <code>for</code> paramétrico de 10 execuções.</li>
<li>No bloco, utilize a instrução: <code>GameObject.CreatePrimitive(PrimitiveType.Cube);</code></li>
<li>Adicione referência lógica para impedir que a malha sofra superposição visual das coordenadas X, Y e Z globais:<br/><code>GameObject novoCubo = GameObject.CreatePrimitive(PrimitiveType.Cube);</code></li>
<li>Modifique a translação através da derivação do iterador do laço (<code>i</code>):<br/><code>novoCubo.transform.position = new Vector3(i * 2.0f, 0, 0);</code></li>
</ol>
<p>Ao compilar e executar o ambiente virtual, os objetos gerados assumem as coordenadas pré-estabelecidas no primeiro instante de tela. Um laço gerador mal projetado em uma função contínua iterativa <code>Update()</code> consumirá rapidamente a memória RAM até instabilizar o software e causar encerramento abrupto.</p>"""

# Chunk 8
c8 = """<section id="unindo-logica">
<h2>5. Unindo Lógica: Inputs e Repetições Aplicadas</h2>
<p>A teoria isolada é útil, mas o design de jogos exige que os sistemas conversem entre si. O verdadeiro poder da lógica de programação se revela quando combinamos a captura da intenção do jogador com as estruturas de automação oferecidas pelos loops.</p>
<h3>5.1. Mecânicas baseadas em Loops e Inputs</h3>
<p>Como podemos unir os dois conceitos aprendidos hoje? Pense em uma mecânica de "Dash" (uma corrida rápida temporária), um ataque que atinge múltiplos alvos, ou um sistema construtor que ergue muros através da repetição instantânea de blocos quando o jogador clica na tela.</p>
<p>Ao projetar uma habilidade especial, você poderia verificar se uma tecla foi pressionada (<code>Input.GetKeyDown</code>). Se for verdadeira, um laço <code>for</code> pode ser acionado para instanciar instantaneamente um escudo de 5 partículas orbitando o jogador, posicionando-os matematicamente em círculo com base no iterador do loop.</p>
<p>A lógica de jogos costuma seguir essa estrutura de causa e efeito orquestrada por algoritmos de verificação iterativa.</p>
</section>"""
r8 = """<section id="unindo-logica">
<h2>5. Estruturas Cíclicas Baseadas em Eventos</h2>
<p>Mecânicas complexas demandam a intercomunicação entre os sistemas. A verificação do input interliga-se perfeitamente com os manipuladores lógicos controlados pela engine estrutural de loops cíclicos.</p>
<h3>5.1. Mecânicas Interconectadas</h3>
<p>Sistemas interativos, desde projéteis sequenciais a geradores de terreno procedural, dependem do input inicial. A leitura aciona um evento único de entrada que impulsiona funções e comportamentos de escala e manipulação (Dash).</p>
<p>Após avaliação das variáveis e da intenção do teclado/joystick (<code>Input.GetKeyDown</code>), métodos de controle ativam, em cascata instantânea, algoritmos de iteração que multiplicam geometrias (ou <i>Particle Systems</i>) nas coordenadas indicadas e pré-processadas.</p>
<p>Os paradigmas estruturais seguem com consistência essa dinâmica sistêmica programada para alocações em frames sequenciais controladas pelo engine processador e pelas rotinas em C#.</p>
</section>"""

# Chunk 9
c9 = """<section id="desafio">
<h2>6. Sistema de Telemetria de Drone</h2>
<p>Chegou o momento de integrar tudo o que foi abordado. Projete e codifique a solução para o problema a seguir.</p>
<p><strong>Cenário:</strong><br/>Você foi contratado para criar um protótipo inicial para o simulador de voo de um Drone em um plano 2D. O Drone (representado por uma Esfera ou Cubo) responde a comandos de propulsão. O seu cliente quer que a movimentação seja responsiva ao teclado e que o drone possua um "sistema de rastreamento de radar" ativado pelo jogador.</p>
<p><strong>Requisitos do Sistema:</strong></p>
<ol>
<li><strong>O Ator Principal:</strong> Deve existir um GameObject na cena para representar o Drone. Um material colorido ajuda na visualização.</li>
<li><strong>Controle de Voo:</strong> O script anexado ao Drone deve capturar o Input dos eixos "Horizontal" e "Vertical" e aplicá-los utilizando <code>transform.Translate</code>. A movimentação precisa ser independente do frame rate (utilizando <code>Time.deltaTime</code>). O inspetor deve permitir ajustar a velocidade global do drone.</li>
<li><strong>O Radar de Varredura (O uso da repetição):</strong> O Drone possui um radar experimental. Quando o jogador apertar a tecla "Espaço", o radar varre a área num raio de ação.
                    <ul>
<li><strong>A Implementação do Radar:</strong> Como ainda não aprendemos colisão complexa de área, você simulará essa mecânica. Quando a tecla Espaço for pressionada, o script deve entrar em um laço de repetição (<code>for</code> ou <code>while</code>).</li>
<li>Este laço deve se repetir exatamente <strong>5 vezes</strong>.</li>
<li>A cada iteração (repetição) do laço, o console deve imprimir a mensagem: <em>"Pulso de radar [numero do pulso] emitido com sucesso."</em>, onde o número do pulso reflete o iterador atual.</li>
</ul>
</li>
<li><strong>Pesquisa e Implementação:</strong> O seu cliente notou que o drone pode voar para fora dos limites da tela do simulador infinitamente, e se perder.
                    <ul>
<li><strong>O Problema:</strong> Como impedir que os valores de posição X e Y (ou Z, dependendo do eixo) do Transform ultrapassem determinados limites numéricos?</li>
<li><strong>A Investigação:</strong> Pesquise na documentação da Unity C# a estrutura matemática <code>Mathf.Clamp</code>.</li>
<li><strong>A Aplicação:</strong> Incorpore <code>Mathf.Clamp</code> na lógica de movimentação do seu script. Imediatamente após calcular o movimento do frame e aplicar ao <code>transform.position</code>, re-atribua o <code>transform.position</code> limitando o eixo Horizontal entre -10 e 10, e o eixo Vertical entre -5 e 5. Lembre-se que você não pode alterar componentes de um Vector3 diretamente (como <code>transform.position.x = 5</code>), você precisa recriar o vetor.</li>
</ul>
</li>
</ol>
<p><strong>O seu objetivo é entregar um único script, anexado ao Drone, que resolva todos os requisitos listados acima.</strong></p>
<p>Reserve um tempo considerável para este desafio. Pense, escreva, erre, corrija a sintaxe, e não hesite em utilizar a documentação oficial ou o próprio editor inteligente do seu ambiente de desenvolvimento para autocompletar e guiar os métodos.</p>"""

r9 = """<section id="desafio">
<h2>6. Mão na massa: Sistema de Telemetria de Drone</h2>
<p>Implemente a lógica de integração estruturada e as especificações técnicas a seguir.</p>
<p><strong>Cenário:</strong> Um simulador de voo para Drone em um eixo bidimensional. A entidade tridimensional responderá a inputs axiais paramétricos do controle vetorial de hardware para simular propulsão.</p>
<p><strong>Requisitos Técnicos do Prototipador:</strong></p>
<ol>
<li><strong>Objeto Mestre:</strong> Integre a entidade Drone à cena referenciando uma <i>Primitive Sphere</i> ou malha cúbica padronizada.</li>
<li><strong>Translação Cíclica:</strong> A classe <i>Controller</i> deve processar os mapeamentos <i>Horizontal</i> e <i>Vertical</i> nos canais do método nativo <code>Translate</code>, assegurando a paridade computacional através de <code>Time.deltaTime</code> e encapsulando um <code>float</code> na aba Inspector para escalonamento visual de velocidade contínua.</li>
<li><strong>Motor do Rastreador de Radar (Laços Iterativos):</strong> Ao captar <code>Input.GetKeyDown(KeyCode.Space)</code>, inicializa-se a simulação matemática do scanner.
                    <ul>
<li>O script desencadeia um iterador (<code>for</code> / <code>while</code>).</li>
<li>A estrutura executa 5 passos lógicos precisos em seu encadeamento sequencial.</li>
<li>A cada salto escalar iterativo, efetiva-se uma chamada padrão de <code>Debug.Log</code> exibindo exatamente: <em>"Pulso de radar [numero do pulso] emitido com sucesso."</em>. Substituindo a flag de colchete pela variável realística instanciada do loop.</li>
</ul>
</li>
<li><strong>Limitadores Matemáticos do Terreno Vetorial:</strong> Deve-se restringir fisicamente a geometria perante o Canvas 2D da câmera utilizando a documentação de referência oficial e as restrições da API (Mathf.Clamp).
                    <ul>
<li>O Drone opera em limite visual máximo onde a faixa cartesiana retém valores vetoriais horizontais de -10 a 10. E, de forma reflexa, os eixos verticais (-5 e 5).</li>
<li>Substitua os subcomponentes de alocação de variável local recriando a instância com a chamada <code>new Vector3(...)</code>, devido à natureza intrínseca limitante de propriedades de leitura na hierarquia de transforms globais na documentação Unity.</li>
</ul>
</li>
</ol>
<p>A codificação deve compor todos os módulos algorítmicos em um escopo estruturado único C# e perfeitamente aplicável à hierarquia root do ator computacional de malha visível.</p>"""

# Chunk 10 (Gabarito intro)
c10 = """<h2>[GABARITOS E RESOLUÇÕES]</h2>
<p><strong>Tente resolver os problemas por conta própria antes de consultar as resoluções abaixo. A prática da resolução de problemas é essencial para o desenvolvimento da lógica de programação.</strong></p>
<h3>Resolução: O Rastreador de Eventos</h3>"""
r10 = """<h2>Gabaritos e Resoluções</h2>
<h3>Resolução: O Rastreador de Eventos</h3>"""

c11 = """<h3>Resolução: Sistema de Telemetria de Drone</h3>
<p>Abaixo, a resolução completa do roteiro solicitado. Note a estrutura limpa e o uso do conceito investigado.</p>"""
r11 = """<h3>Resolução: Sistema de Telemetria de Drone</h3>
<p>Estrutura consolidada para o roteiro técnico.</p>"""

c12 = """}</code></pre>
<p>Com isso, concluímos a implementação das mecânicas de interação e estruturas de repetição na engine.</p>
</section>"""
r12 = """}</code></pre>
</section>"""

replacements = [
    (c1, r1), (c2, r2), (c3, r3), (c4, r4), (c5, r5),
    (c6, r6), (c7, r7), (c8, r8), (c9, r9), (c10, r10), (c11, r11), (c12, r12)
]

new_content = content
for c, r in replacements:
    if c in new_content:
        new_content = new_content.replace(c, r)
    else:
        print(f"FAILED TO FIND CHUNK:\n{c[:50]}...")

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("Replacement complete.")
