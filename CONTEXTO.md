# CONTEXTO · Site Grupo Almeida Transportes

Transportadora / operador logístico com sede em Contagem/MG. Instagram @grupoalmeida.transpotes, site atual grupoalmeidatransportes.com.br.
Feito em 10/12/2026 na mesma lógica do site do Recanto Almeida (`KelvinSantos-pixel/recanto-almeida`), com as cores da logo.

## Estado
- **Prévia publicada (10/12/2026, com o "sim" do Kelvin):** https://kelvinsantos-pixel.github.io/grupo-almeida/ · repositório `KelvinSantos-pixel/grupo-almeida` (público, GitHub Pages na `main`). Tem `noindex` (não aparece no Google) até o cliente aprovar. Ir para o domínio do cliente só com o OK do Grupo Almeida e o CNPJ no rodapé.
- `docs/planejamento.md` — os 6 documentos. `docs/index-v1.html` = cópia da versão 1 (com cotação).
- **Objetivo (Kelvin, 10/12/2026): mostrar a empresa e gerar valor ao cliente. NÃO é site de orçamento** — sem formulário de cotação; contato só por WhatsApp/telefone/e-mail.

## Onde está cada coisa
- `index.html` é a página única, em **português, inglês e espanhol na mesma página** (Kelvin, 10/12/2026). Usa `css/site.css`, `js/i18n-en.js` e `js/i18n-es.js` (textos traduzidos, gerados) e `js/site.js` (WhatsApp no topo: `WA`, `WA2`; textos do JS nas três línguas no objeto `TXT`: `pt`, `en`, `es`).
- Seletor PT/EN/ES no cabeçalho (`.langs`: botão `#lang` + menu `#lang-menu`), troca na hora, sem recarregar. `?lang=en` / `?lang=es` abrem direto; sem parâmetro, segue o idioma do navegador (pt, es, senão en). `en/index.html` só redireciona para `?lang=en` (link antigo).
- **Para mudar texto:** editar `index.html`, ajustar o par em `PAIRS` de `docs/make_en.py` (inglês) **e** em `PAIRS_ES` de `docs/pairs_es.py` (espanhol), e rodar `python -I docs/build_i18n.py` (para se algum par não bater). **Não rodar mais o `make_en.py`** (ele recriaria a página separada).
- Seções (v2): topo com vídeo `midia/hero.mp4` (botão pausar; parado com "reduzir movimento") e link de rastreio, faixa de números, faixa "O que você procura?" em cartões brancos sobre o fim do vídeo, visível na primeira tela (4 atalhos: Serviços, Rastrear, Pedir coleta, WhatsApp; ideia do site jfaeletronicos.com), galeria `#frota` com filtros e ampliada com setas (array `FOTOS`), abas de serviço `#servicos`, mapa de rotas reais `#rotas` (array `ROTAS`, legendas do Instagram), "Mais que frete" `#vitrine` (carreta personalizada para feira), linha do tempo `#entrega`, quem somos `#sobre` com valores clicáveis, rastreio `#rastreio`, dúvidas com busca + glossário + portais, contato, barra no celular (Rastrear | Falar com a gente).
- Rastreio: envia `nf_numero` + `pesquisar_nf` por POST para `https://www.grupoalmeidatransportes.com.br/`, em nova aba. Depende do sistema atual continuar no ar.
- `img/` — logo do site atual (`logo.png`, `logo-marca.png`, `logo-branco.png` feita aqui para fundo escuro, `icone.png`), fotos do site atual (`hero-tanque`, `tubos`, `munck-tubos`, `munck-vermelho`, `bitrem`, `tanques-inox`) e miniaturas de posts do Instagram (`estrutura`, `tanque-2`, `agro-maquinas`, `conteiner`, `agrishow`, 640 px, baixa resolução). `og.jpg` = imagem de compartilhamento.
- `fonts/` — Figtree (a mesma do Recanto), em todo o site.
- Cores da logo: azul `#1f6bd6`, azul-escuro `#163a78`, marinho `#0b1628`, prata `#aeb4bd` (degradê `--metal`), gelo `#f2f5f9`.

- **v3 (10/12/2026, Kelvin: "algo inovador", "imponência", "dá conta do recado", "propriedade no que fala"):**
  - Estrada que acompanha a rolagem (`#trip`): na lateral direita em telas ≥1360 px (paradas clicáveis, caminhão anda com a rolagem, fica verde na Chegada); barra fina sob o cabeçalho nas menores.
  - `#missoes` "Carga difícil? A gente dá conta.": só fatos já publicados (8 contêineres/90 km de terra, 4 tratores numa carreta, estruturas inteiras RS→SP, 5 países). Números contam ao aparecer.
  - `#carga` "O que você precisa levar?": 5 tipos; a resposta mostra como a empresa leva, o que avalia antes de sair e um "Já feito" real; ajusta o filtro das fotos, a aba de serviço, a rota do mapa e a mensagem de todos os botões de WhatsApp (dados em `PF` e `TXT.*.perfis`).
  - Motion (pesquisa no Pinterest): letreiros gigantes vazados que deslizam (`.bigword`), cartões com inclinação 3D no mouse (`.tilt`), zoom no vídeo do topo ao rolar. Tudo desligado com "reduzir movimento".
  - Ideia guardada para depois: "modo campo" (versão leve para sinal fraco).
- **Posicionamento (Kelvin, 10/12/2026): empresa de inteligência em transporte, cara de solução em logística e transporte, não de "operador".** Cabeçalho: "INTELIGÊNCIA EM TRANSPORTE"; rodapé: "SOLUÇÕES EM LOGÍSTICA E TRANSPORTE"; menu e seção "Soluções" (era Serviços). A imagem oficial do logo (`img/logo-branco.png`) traz "OPERADOR LOGÍSTICO E TRANSPORTES" escrito: não usar no site; mudar a marca é decisão do cliente.
- Sem janela flutuante de atendimento (Kelvin: "atrapalha", 10/12/2026). Rodapé com "Voltar ao topo".

## Confirmado (site atual e Instagram, 10/12/2026)
- "Há 18 anos" (bio do Instagram; o site de 2024 dizia "mais de 16"). Brasil e Mercosul. Zona rural ou urbana, dedicada ou fracionada (no Instagram).
- Sede: Rua Tinguassu, 472, Novo Eldorado, Contagem/MG, CEP 32341-210. Pontos de apoio em Curitiba/PR, Salvador/BA e Manaus/AM.
- Agro, indústria, cargas indivisíveis e dedicadas. **Carga fracionada fica fora do site (Kelvin, 10/12/2026).** Missão e valores do site atual.
- (31) 98446-7200 e (31) 99122-4323, os dois como WhatsApp (decisão do Kelvin, 10/12/2026). Nos formulários a pessoa escolhe para qual enviar; o 98446-7200 vem marcado e é o do botão flutuante, administrativo@grupoalmeidatransportes.com.br.

## Falta confirmar com o cliente
- PABX (31) 3965-3088 (tirado do fim de um reel; está no contato e no rodapé). Monitoramento (31) 98804-0242 (post de jan/2025) não foi usado no site.
- Listas "O que a gente avalia antes de sair" de cada tipo de carga (escritas aqui a partir do site, não vieram do cliente).
- Texto dos valores clicáveis (explicação curta de cada valor foi escrita aqui, não veio do site deles).
- CNPJ / razão social para o rodapé.
- Tipos de veículo da frota (o painel só sugere o tipo que costuma atender e avisa que é estimativa), se têm munck próprio, armazenagem.
- Depoimentos (estão num destaque do Instagram que pede login) e fotos em alta resolução.
- Se o rastreio por POST de outro endereço funciona no sistema deles.

## Não usar
- Preço, prazo ou número de entregas/clientes sem confirmação. Depoimentos inventados.
