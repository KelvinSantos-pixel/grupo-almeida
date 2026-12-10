import sys, os, re
src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding='utf-8').read()

def rep(a, b, count=1):
    global t
    n = t.count(a)
    assert n == count, f'{n}x: {a[:90]}'
    t = t.replace(a, b)

# cabeçalho do documento
rep('<html lang="pt-BR">', '<html lang="en" data-base="../">')
rep('<title>Grupo Almeida Transportes · Operador logístico em Contagem/MG para todo o Brasil e Mercosul</title>',
    '<title>Grupo Almeida Transportes · Road freight from Minas Gerais to all of Brazil and Mercosur</title>')
rep('content="Há 18 anos no transporte rodoviário de cargas. Agro, indústria, cargas indivisíveis e dedicadas, em zona urbana ou rural, para todo o Brasil e o Mercosul."',
    'content="18 years in road freight. Agribusiness, industry, oversized and dedicated loads, in cities or the countryside, across Brazil and Mercosur."')
rep('content="Grupo Almeida Transportes · Sua carga na estrada certa"', 'content="Grupo Almeida Transportes · Your cargo on the right road"')
rep('content="Agro, indústria, cargas indivisíveis e dedicadas. Brasil e Mercosul, zona urbana ou rural."',
    'content="Agribusiness, industry, oversized and dedicated loads. Brazil and Mercosur, cities or countryside."')
rep('"description": "Operador logístico e transportes: agro, indústria, cargas indivisíveis e dedicadas, em todo o Brasil e no Mercosul."',
    '"description": "Logistics operator and road freight: agribusiness, industry, oversized and dedicated loads, across Brazil and Mercosur."')
rep('href="./">', 'href="../">')
rep('hreflang="en" href="en/">', 'hreflang="en" href="./">')
# caminhos
for a in ['href="img/', 'src="img/', 'poster="img/', 'src="midia/', 'href="css/', 'src="js/', 'href="fonts/', 'content="img/']:
    t = t.replace(a, a.replace('="', '="../'))
rep('<a class="lang" href="en/" hreflang="en" lang="en" aria-label="English version">EN</a>',
    '<a class="lang" href="../" hreflang="pt-BR" lang="pt-BR" aria-label="Versão em português">PT</a>')

PAIRS = [
 ('Pular para o conteúdo', 'Skip to content'),
 ('aria-label="Principal"', 'aria-label="Main"'),
 ('aria-label="Grupo Almeida, voltar ao início"', 'aria-label="Grupo Almeida, back to top"'),
 ('<small>OPERADOR LOGÍSTICO E TRANSPORTES</small>', '<small>LOGISTICS AND ROAD FREIGHT</small>'),
 ('aria-label="Abrir menu"', 'aria-label="Open menu"'),
 ('<a href="#frota">Frota</a>\n', '<a href="#frota">Fleet</a>\n'),
 ('<a href="#servicos">Serviços</a>\n', '<a href="#servicos">Services</a>\n'),
 ('<a href="#rotas">Rotas</a>\n', '<a href="#rotas">Routes</a>\n'),
 ('<a href="#sobre">Quem somos</a>\n', '<a href="#sobre">About us</a>\n'),
 ('<a href="#rastreio">Rastreio</a>\n', '<a href="#rastreio">Tracking</a>\n'),
 ('<a href="#duvidas">Dúvidas</a>\n', '<a href="#duvidas">FAQ</a>\n'),
 ('class="btn btn-primary">Fale com a gente</a>', 'class="btn btn-primary">Contact us</a>'),
 ('aria-label="Pausar o vídeo de fundo"', 'aria-label="Pause background video"'),
 ('<span>Pausar vídeo</span>', '<span>Pause video</span>'),
 ('<b>18 anos</b>Contagem/MG · Brasil e Mercosul', '<b>18 years</b>Contagem/MG · Brazil and Mercosur'),
 ('<span class="ln"><span>Sua carga</span></span><span class="ln"><span>na estrada certa,</span></span><span class="ln"><span><em>da coleta à entrega.</em></span></span>',
  '<span class="ln"><span>Your cargo</span></span><span class="ln"><span>on the right road,</span></span><span class="ln"><span><em>from pickup to delivery.</em></span></span>'),
 ('Transporte rodoviário para o agro e a indústria: cargas indivisíveis e dedicadas, em zona urbana ou rural. Saímos da região de BH para todo o Brasil e o Mercosul.',
  'Road freight for agribusiness and industry: oversized and dedicated loads, in cities or the countryside. From the Belo Horizonte region to all of Brazil and Mercosur.'),
 ('>Conheça nossa operação<', '>See our operation<'),
 ('>Ver rotas que já fizemos<', '>Routes we have run<'),
 ('Já é cliente? <a href="#rastreio">Rastreie sua carga pela nota fiscal</a>.', 'Already a customer? <a href="#rastreio">Track your cargo by invoice number</a>.'),
 ('>O que você procura?<', '>What are you looking for?<'),
 ('<b>Serviços</b><span>Encontre pelo tipo de carga</span>', '<b>Services</b><span>Find by type of cargo</span>'),
 ('<b>Rastrear carga</b><span>Pelo número da nota fiscal</span>', '<b>Track cargo</b><span>By invoice number</span>'),
 ('<b>Pedir coleta</b><span>Portal do cliente cadastrado</span>', '<b>Request pickup</b><span>Registered customer portal</span>'),
 ('<b>Falar com a equipe</b><span>Atendimento pelo WhatsApp</span>', '<b>Talk to the team</b><span>Support on WhatsApp</span>'),
 ('<strong>18 anos</strong><span>no transporte de cargas</span>', '<strong>18 years</strong><span>in road freight</span>'),
 ('<strong>4 bases</strong><span>Contagem, Curitiba, Salvador e Manaus</span>', '<strong>4 bases</strong><span>Contagem, Curitiba, Salvador and Manaus</span>'),
 ('<strong>Brasil + Mercosul</strong>', '<strong>Brazil + Mercosur</strong>'),
 ('<span>rotas nacionais e internacionais</span>', '<span>domestic and international routes</span>'),
 ('<strong>Urbana e rural</strong><span>a gente vai onde a carga está</span>', '<strong>City and countryside</strong><span>we go where the cargo is</span>'),
 ('<p class="kicker">Frota e operações</p>', '<p class="kicker">Fleet and operations</p>'),
 ('Carga de verdade, <em>na estrada todo dia</em>', 'Real cargo, <em>on the road every day</em>'),
 ('aria-label="Fotos anteriores"', 'aria-label="Previous photos"'),
 ('aria-label="Próximas fotos"', 'aria-label="Next photos"'),
 ('aria-label="Pausar as fotos"', 'aria-label="Pause photos"'),
 ('aria-label="Filtrar fotos"', 'aria-label="Filter photos"'),
 ('data-f="">Todas</button>', 'data-f="">All</button>'),
 ('data-f="agro">Agro</button>', 'data-f="agro">Agribusiness</button>'),
 ('data-f="ind">Indústria</button>', 'data-f="ind">Industry</button>'),
 ('data-f="indiv">Indivisíveis</button>', 'data-f="indiv">Oversized</button>'),
 ('data-f="munck">Munck e contêiner</button>', 'data-f="munck">Crane & container</button>'),
 ('aria-label="Fotos das operações"', 'aria-label="Operation photos"'),
 ('aria-label="Foto anterior"', 'aria-label="Previous photo"'),
 ('aria-label="Próxima foto"', 'aria-label="Next photo"'),
 ('aria-label="Fechar"', 'aria-label="Close"'),
 ('<p class="kicker">Serviços</p><h2 id="t-serv">O que a gente <em>transporta</em></h2>', '<p class="kicker">Services</p><h2 id="t-serv">What we <em>haul</em></h2>'),
 ('Cada carga pede um caminhão, uma amarração e um cuidado diferentes. Escolha o tipo e veja como a gente trabalha.', 'Every load calls for a different truck, tie-down and care. Pick a type and see how we work.'),
 ('aria-label="Tipos de transporte"', 'aria-label="Types of transport"'),
 ('aria-selected="true">Agro</button>', 'aria-selected="true">Agribusiness</button>'),
 ('tabindex="-1">Indústria</button>', 'tabindex="-1">Industry</button>'),
 ('tabindex="-1">Cargas indivisíveis</button>', 'tabindex="-1">Oversized loads</button>'),
 ('tabindex="-1">Dedicada</button>', 'tabindex="-1">Dedicated</button>'),
 ('alt="Carreta com quatro tratores amarrados, pronta para sair"', 'alt="Trailer with four tractors strapped down, ready to go"'),
 ('Do fabricante <em>até a fazenda</em>', 'From the factory <em>to the farm</em>'),
 ('Tratores, implementos e insumos levados até onde o asfalto acaba. A gente atende zona rural e combina o acesso antes de sair.', 'Tractors, implements and supplies taken to where the pavement ends. We serve rural areas and agree on access before we leave.'),
 ('<li>Tratores e implementos em carreta, com amarração por cinta</li><li>Entrega em fazenda, com ponto de referência combinado</li><li>Munck para descarregar onde não tem equipamento</li><li>Presença em feiras do setor, como a Agrishow</li>',
  '<li>Tractors and implements on trailers, strapped down</li><li>Farm delivery, with an agreed landmark</li><li>Crane truck to unload where there is no equipment</li><li>Present at industry fairs such as Agrishow</li>'),
 ('<b>Atende:</b> revendas de máquinas, cooperativas, produtores e fabricantes de implementos.', '<b>For:</b> machinery dealers, cooperatives, farmers and implement makers.'),
 ('alt="Carreta carregada com bobinas embaladas em galpão industrial"', 'alt="Trailer loaded with wrapped coils in an industrial warehouse"'),
 ('<figcaption>Carga industrial</figcaption>', '<figcaption>Industrial cargo</figcaption>'),
 ('Para a indústria <em>não parar</em>', 'Keeping industry <em>running</em>'),
 ('Matéria-prima, equipamentos e produto acabado, com coleta agendada e acompanhamento até a entrega.', 'Raw materials, equipment and finished goods, with scheduled pickup and follow-up until delivery.'),
 ('<li>Bobinas, big bags, madeira, tanques e estruturas</li><li>Coleta e entrega com horário combinado</li><li>Rastreio pela nota fiscal</li><li>Rotas para todo o Brasil e o Mercosul</li>',
  '<li>Coils, big bags, timber, tanks and structures</li><li>Pickup and delivery at agreed times</li><li>Tracking by invoice number</li><li>Routes across Brazil and Mercosur</li>'),
 ('<b>Atende:</b> indústrias, distribuidoras e construtoras.', '<b>For:</b> manufacturers, distributors and construction companies.'),
 ('alt="Estruturas metálicas grandes amarradas em carreta"', 'alt="Large steel structures strapped on a trailer"'),
 ('Grande demais para dividir? <em>A gente leva inteira.</em>', 'Too big to split? <em>We haul it whole.</em>'),
 ('Carga indivisível é a que não pode ser desmontada: estruturas metálicas, tanques, tubos de grande diâmetro e máquinas. Ela pede planejamento de rota e, às vezes, licença especial.',
  'An oversized (indivisible) load is one that cannot be taken apart: steel structures, tanks, large-diameter pipes and machines. It needs route planning and, sometimes, a special permit.'),
 ('<li>Estudo das medidas e do peso antes da viagem</li><li>Carreta adequada e amarração reforçada</li><li>Munck para içar e posicionar</li><li>Licença especial de trânsito (AET) quando a medida exige</li>',
  '<li>Size and weight review before the trip</li><li>The right trailer and reinforced tie-down</li><li>Crane truck to lift and place</li><li>Special transit permit (AET) when the size requires it</li>'),
 ('<b>Atende:</b> caldeirarias, metalúrgicas, obras e fabricantes de equipamentos.', '<b>For:</b> boilermakers, metalworks, job sites and equipment makers.'),
 ('alt="Bitrem baú prateado"', 'alt="Silver B-double box trailer"'),
 ('<figcaption>Um caminhão só para a carga</figcaption>', '<figcaption>One truck just for the load</figcaption>'),
 ('Um caminhão <em>só para a sua carga</em>', 'A truck <em>just for your cargo</em>'),
 ('Carga dedicada (lotação): o veículo sai da origem direto para o destino, sem parar para outras entregas.', 'Dedicated load (full truckload): the vehicle goes straight from origin to destination, with no stops for other deliveries.'),
 ('<li>Veículo exclusivo, do tamanho da carga</li><li>Saída direta, sem transbordo</li><li>Baú, carreta aberta ou com munck</li><li>Brasil e Mercosul</li>',
  '<li>Exclusive vehicle, sized to the load</li><li>Direct trip, no transshipment</li><li>Box truck, flatbed or crane truck</li><li>Brazil and Mercosur</li>'),
 ('<b>Atende:</b> cargas urgentes, de alto valor ou que enchem um caminhão.', '<b>For:</b> urgent or high-value loads, or loads that fill a truck.'),
 ('<p class="kicker">Rotas reais</p><h2 id="t-rotas">Por onde a gente <em>já passou</em></h2>', '<p class="kicker">Real routes</p><h2 id="t-rotas">Where we <em>have been</em></h2>'),
 ('Algumas viagens que mostramos no Instagram. Toque numa rota para ver o caminho no mapa e a carga que foi.', 'Some of the trips we have shared on Instagram. Tap a route to see it on the map and what was hauled.'),
 ('aria-label="Mapa esquemático do Brasil com rotas feitas pelo Grupo Almeida e as bases"', 'aria-label="Schematic map of Brazil with routes run by Grupo Almeida and its bases"'),
 ('></i>Sede</span>', '></i>Head office</span>'),
 ('></i>Ponto de apoio</span>', '></i>Support base</span>'),
 ('></i>Origem / destino</span>', '></i>Origin / destination</span>'),
 ('alt="Cavalo mecânico com a marca Grupo Almeida, à noite"', 'alt="Grupo Almeida branded truck tractor at night"'),
 ('alt="Carreta com a identidade visual de um cliente, pronta para uma feira"', 'alt="Trailer wrapped in a customer\'s branding, ready for a trade fair"'),
 ('<p class="kicker">Mais que frete</p>', '<p class="kicker">More than freight</p>'),
 ('Na feira, a carga <em>também é vitrine</em>', 'At the fair, the cargo <em>is a showcase too</em>'),
 ('Um cliente precisava levar os produtos para uma feira importante. A gente preparou uma carreta especial, com a identidade visual da empresa dele: a viagem virou propaganda na estrada e no evento.',
  'A customer needed to take its products to a major trade fair. We prepared a special trailer with the customer\'s branding: the trip became advertising on the road and at the event.'),
 ('É assim que a gente pensa o transporte: entender o que o negócio do cliente precisa, além de levar a carga do ponto A ao B.', 'That is how we see transport: understanding what the customer\'s business needs, beyond moving cargo from A to B.'),
 ('<p class="kicker">Como funciona</p><h2 id="t-entrega">Uma entrega <em>com a gente</em></h2>', '<p class="kicker">How it works</p><h2 id="t-entrega">A delivery <em>with us</em></h2>'),
 ('Toque em cada parada e veja o que acontece com a carga, do primeiro contato à entrega.', 'Tap each stop to see what happens to the cargo, from first contact to delivery.'),
 ('aria-label="Etapas da entrega"', 'aria-label="Delivery stages"'),
 ('<b>Planejamento</b><small>rota e veículo</small>', '<b>Planning</b><small>route and vehicle</small>'),
 ('<b>Coleta</b><small>data combinada</small>', '<b>Pickup</b><small>agreed date</small>'),
 ('<b>Carregamento</b><small>e amarração</small>', '<b>Loading</b><small>and tie-down</small>'),
 ('<b>Na estrada</b><small>rastreio pela NF</small>', '<b>On the road</b><small>invoice tracking</small>'),
 ('<b>Entrega</b><small>e conferência</small>', '<b>Delivery</b><small>and check</small>'),
 ('alt="Caminhão com carga de madeira amarrada"', 'alt="Truck with a strapped timber load"'),
 ('alt="Carreta com estruturas metálicas em frente a galpão"', 'alt="Trailer with steel structures in front of a warehouse"'),
 ('<span>anos no mercado<br>logístico</span>', '<span>years in<br>logistics</span>'),
 ('<p class="kicker">Quem somos</p>', '<p class="kicker">About us</p>'),
 ('Logística feita <em>por quem está na estrada</em>', 'Logistics run <em>by people on the road</em>'),
 ('O Grupo Almeida Transportes nasceu para oferecer soluções em transporte rodoviário, armazenagem e distribuição. Ao longo dos anos, investimos em renovação de frota, tecnologia e capacitação das pessoas, com gestão da coleta até a entrega.',
  'Grupo Almeida Transportes was founded to offer road freight, warehousing and distribution solutions. Over the years we have invested in fleet renewal, technology and training, managing every step from pickup to delivery.'),
 ('Somos especialistas em transporte para o agro e a indústria, cargas indivisíveis e dedicadas, sempre com soluções pensadas para cada cliente.', 'We specialize in transport for agribusiness and industry, oversized and dedicated loads, always with solutions designed for each customer.'),
 ('<b>Missão</b><p>Uma relação custo-benefício saudável para o cliente, com preço competitivo e retorno ágil, íntegro e transparente.</p>', '<b>Mission</b><p>A healthy cost-benefit for the customer, with competitive prices and fast, honest and transparent service.</p>'),
 ('<b>No que a gente acredita</b>', '<b>What we believe in</b>'),
 ('aria-label="Valores"', 'aria-label="Values"'),
 ('data-v="0">Ética</button>', 'data-v="0">Ethics</button>'),
 ('data-v="1">Integridade</button>', 'data-v="1">Integrity</button>'),
 ('data-v="2">Responsabilidade social</button>', 'data-v="2">Social responsibility</button>'),
 ('data-v="3">Lealdade</button>', 'data-v="3">Loyalty</button>'),
 ('Já é cliente? Rastreie sua carga</h2><p>Só precisa do número da nota fiscal. O resultado abre no sistema de rastreio da empresa, em outra aba.</p>',
  'Already a customer? Track your cargo</h2><p>All you need is the invoice (nota fiscal) number. The result opens in our tracking system, in a new tab (in Portuguese).</p>'),
 ('<label class="sr" for="t-nf">Número da nota fiscal</label>', '<label class="sr" for="t-nf">Invoice number</label>'),
 ('placeholder="Nº da nota fiscal"', 'placeholder="Invoice number"'),
 ('</svg>Rastrear</button>', '</svg>Track</button>'),
 ('<p class="kicker">Dúvidas</p><h2 id="t-duv">Perguntas <em>frequentes</em></h2>', '<p class="kicker">FAQ</p><h2 id="t-duv">Frequently asked <em>questions</em></h2>'),
 ('Digite uma palavra para filtrar. Não achou a resposta? Use o botão de atendimento.', 'Type a word to filter. Didn\'t find the answer? Talk to us on WhatsApp.'),
 ('<label class="sr" for="faq-q">Buscar nas dúvidas</label>', '<label class="sr" for="faq-q">Search the FAQ</label>'),
 ('placeholder="Ex.: rural, munck, Mercosul"', 'placeholder="E.g. rural, crane, Mercosur"'),
 ('<summary>Vocês atendem zona rural?</summary><p>Sim. Atendemos zona urbana e rural, inclusive entregas com longos trechos de estrada de terra, como a de 8 contêineres para Vila Bela da Santíssima Trindade/MT.</p>',
  '<summary>Do you serve rural areas?</summary><p>Yes. We serve cities and the countryside, including deliveries with long stretches of dirt road, such as 8 containers to Vila Bela da Santíssima Trindade/MT.</p>'),
 ('<summary>Fazem transporte para fora do Brasil?</summary><p>Sim, atendemos o Brasil e os países do Mercosul: Argentina, Paraguai, Uruguai e Bolívia.</p>',
  '<summary>Do you haul outside Brazil?</summary><p>Yes, we serve Brazil and the Mercosur countries: Argentina, Paraguay, Uruguay and Bolivia.</p>'),
 ('<summary>O que é carga dedicada?</summary><p>É o transporte em lotação: o caminhão é exclusivo para uma carga e vai direto da origem ao destino, sem parar para outras entregas.</p>',
  '<summary>What is a dedicated load?</summary><p>It is full-truckload transport: the truck carries only one load and goes straight from origin to destination, with no stops for other deliveries.</p>'),
 ('<summary>O que é carga indivisível?</summary><p>É a carga que não pode ser desmontada para o transporte, como tanques, tubos de grande diâmetro, estruturas e máquinas. Quando passa das medidas comuns, pode precisar de licença especial (AET).</p>',
  '<summary>What is an oversized load?</summary><p>A load that cannot be taken apart for transport, such as tanks, large-diameter pipes, structures and machines. Above standard dimensions it may need a special permit (AET).</p>'),
 ('<summary>Como rastreio minha carga?</summary><p>Use o campo "Rastreie sua carga" com o número da nota fiscal. O resultado abre no sistema de rastreio da empresa.</p>',
  '<summary>How do I track my cargo?</summary><p>Use the "Track your cargo" field with the invoice number. The result opens in our tracking system.</p>'),
 ('<summary>Vocês têm munck e transportam contêiner?</summary><p>Sim, temos operações com caminhão munck para carregar e descarregar no local, inclusive contêineres.</p>',
  '<summary>Do you have crane trucks and haul containers?</summary><p>Yes, we operate crane trucks (munck) to load and unload on site, including containers.</p>'),
 ('<summary>Onde ficam as bases?</summary><p>A sede fica em Contagem/MG, na região de BH. Temos pontos de apoio em Curitiba/PR, Salvador/BA e Manaus/AM.</p>',
  '<summary>Where are your bases?</summary><p>Our head office is in Contagem/MG, in the Belo Horizonte region. We have support bases in Curitiba/PR, Salvador/BA and Manaus/AM.</p>'),
 ('<summary>Como trabalho no Grupo Almeida?</summary><p>Motoristas e equipe enviam os dados pela página Trabalhe conosco, logo abaixo.</p>',
  '<summary>How can I work at Grupo Almeida?</summary><p>Drivers and staff can send their details through the Careers page below (in Portuguese).</p>'),
 ('Nada encontrado. Tente outra palavra ou fale com a gente pelo botão de atendimento.', 'Nothing found. Try another word or talk to us on WhatsApp.'),
 ('<h3>Termos do transporte</h3>', '<h3>Freight terms</h3>'),
 ('<dt>Lotação</dt><dd>Carga dedicada: um caminhão só para ela.</dd>', '<dt>Lotação (FTL)</dt><dd>Dedicated load: one truck just for it.</dd>'),
 ('<dd>Conhecimento de transporte eletrônico, o documento fiscal do frete.</dd>', '<dd>Electronic bill of lading, the tax document for freight in Brazil.</dd>'),
 ('<dd>Autorização especial de trânsito, para cargas acima das medidas comuns.</dd>', '<dd>Special transit permit for loads above standard dimensions.</dd>'),
 ('<dt>Munck</dt><dd>Guindaste montado no caminhão, para carregar e descarregar sem equipamento no local.</dd>', '<dt>Munck</dt><dd>Truck-mounted crane, to load and unload without equipment on site.</dd>'),
 ('<b>Solicitação de coleta</b><span>Para clientes cadastrados pedirem coleta.</span><i>Entrar →</i>', '<b>Pickup request</b><span>For registered customers (in Portuguese).</span><i>Sign in →</i>'),
 ('<b>Trabalhe conosco</b><span>Motoristas e equipe: envie seus dados.</span><i>Enviar currículo →</i>', '<b>Careers</b><span>Drivers and staff: send your details (in Portuguese).</span><i>Apply →</i>'),
 ('<b>Área restrita</b><span>Acesso da equipe Grupo Almeida.</span><i>Entrar →</i>', '<b>Staff area</b><span>Grupo Almeida team access.</span><i>Sign in →</i>'),
 ('<p class="kicker">Contato</p>', '<p class="kicker">Contact</p>'),
 ('Vamos <em>conversar</em>', 'Let\'s <em>talk</em>'),
 ('<p>Fale com a equipe pelo canal que for mais fácil para você.</p>', '<p>Reach the team on whichever channel suits you.</p>'),
 ('<small>Telefone (PABX)</small>(31) 3965-3088', '<small>Phone</small>+55 31 3965-3088'),
 ('<small>Sede</small>Rua Tinguassu, 472, Novo Eldorado, Contagem/MG', '<small>Head office</small>Rua Tinguassu, 472, Novo Eldorado, Contagem/MG, Brazil'),
 ('alt="Grupo Almeida, operador logístico e transportes"', 'alt="Grupo Almeida, logistics and road freight"'),
 ('<p>Transporte rodoviário de cargas para o agro e a indústria, no Brasil e no Mercosul.</p>', '<p>Road freight for agribusiness and industry, in Brazil and Mercosur.</p>'),
 ('<h3>Navegue</h3>', '<h3>Explore</h3>'),
 ('<li><a href="#frota">Frota</a></li><li><a href="#servicos">Serviços</a></li><li><a href="#rotas">Rotas</a></li><li><a href="#sobre">Quem somos</a></li><li><a href="#rastreio">Rastreio de carga</a></li>',
  '<li><a href="#frota">Fleet</a></li><li><a href="#servicos">Services</a></li><li><a href="#rotas">Routes</a></li><li><a href="#sobre">About us</a></li><li><a href="#rastreio">Cargo tracking</a></li>'),
 ('<h3>Sede</h3><p>Rua Tinguassu, 472, Novo Eldorado<br>Contagem/MG · CEP 32341-210</p>', '<h3>Head office</h3><p>Rua Tinguassu, 472, Novo Eldorado<br>Contagem/MG · 32341-210 · Brazil</p>'),
 ('Telefone: <a href="tel:+553139653088">(31) 3965-3088</a>', 'Phone: <a href="tel:+553139653088">+55 31 3965-3088</a>'),
 ('<b>Privacidade:</b> este site não usa cookies nem rastreadores e não guarda dados. O número da nota fiscal vai direto para o sistema de rastreio da empresa.',
  '<b>Privacy:</b> this site uses no cookies or trackers and stores no data. The invoice number goes straight to the company\'s tracking system.'),
 ('Todos os direitos reservados.', 'All rights reserved.'),
 ('>Voltar ao topo ↑</a>', '>Back to top ↑</a>'),
 ('<a class="btn btn-line" href="#rastreio">Rastrear carga</a>', '<a class="btn btn-line" href="#rastreio">Track cargo</a>'),
 ('<a class="btn btn-wa" href="#contato">Falar com a gente</a>', '<a class="btn btn-wa" href="#contato">Contact us</a>'),
]
for a, b in PAIRS:
    rep(a, b)
# WhatsApp: números com +55 e mensagem em inglês
t = t.replace('data-msg="Olá! Vim pelo site do Grupo Almeida."', 'data-msg="Hello! I found you on the Grupo Almeida website."')
t = t.replace('(31) 98446-7200', '+55 31 98446-7200').replace('(31) 99122-4323', '+55 31 99122-4323')
# bandeiras
for a, b in [('Brasil', 'Brazil'), ('Paraguai', 'Paraguay'), ('Uruguai', 'Uruguay'), ('Bolívia', 'Bolivia')]:
    t = t.replace(f'aria-label="{a}"><title>{a}</title>', f'aria-label="{b}"><title>{b}</title>')

os.makedirs(os.path.dirname(dst), exist_ok=True)
open(dst, 'w', encoding='utf-8').write(t)
# sobras em português
body = re.sub(r'<script.*?</script>|<svg.*?</svg>|<style.*?</style>', '', t[t.index('<body>'):], flags=re.S)
txt = re.sub(r'<[^>]+>', ' ', body)
words = ['ção', 'ões', ' de ', ' da ', ' do ', ' para ', ' com ', ' nossa', ' você', 'carga', 'Já ', ' não ']
left = sorted({w for w in words if w in txt})
print('PT left:', left)
for w in left:
    for m in re.finditer(re.escape(w), txt):
        print('  ...', txt[max(0, m.start()-50):m.end()+40].replace('\n', ' ').strip())
        break
