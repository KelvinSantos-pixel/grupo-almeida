# Grupo Almeida Transportes · planejamento (planejar-e-publicar)

Pedido do Kelvin (10/12/2026): site novo para o Grupo Almeida, na mesma lógica do Recanto Almeida, com as cores da marca.

## 1. Produto
- Para quem: indústrias, empresas do agro, distribuidores e quem precisa mandar carga de MG para o Brasil e o Mercosul (urbana ou rural, dedicada ou fracionada).
- O que faz: mostra a empresa e a frota (fotos reais), explica cada tipo de transporte, deixa rastrear a carga pela nota fiscal (no sistema que eles já têm) e leva para o WhatsApp com o pedido de cotação pronto.
- Fica de fora: preço, prazo calculado, contratação online, área do cliente nova (continua a atual), depoimentos (estão num destaque do Instagram que só abre com login).

## 2. Técnico
- Um `index.html` (HTML + CSS + JS puro), fotos em `img/` (webp), fonte Figtree hospedada em `fonts/`.
- Sem banco, sem servidor, sem serviço pago. Hospedagem a decidir com o Kelvin (GitHub Pages como o Recanto, ou o domínio atual deles).
- Rastreio: o formulário envia `nf_numero` + `pesquisar_nf` (POST) para o site atual deles, em nova aba. Trabalhe conosco, Solicitação de coleta e Área restrita continuam nas páginas atuais.

## 3. Fluxo
- "Pedir cotação" → rola até a cotação. Botões de WhatsApp → `wa.me/<WA>` com mensagem pronta.
- Topo: cartão com duas abas. Cotar (origem, destino, tipo de carga) → WhatsApp. Rastrear (nº da NF) → resultado no sistema atual.
- Abas de serviço → botão marca o tipo de carga na cotação.
- "Monte sua cotação": tipo, peso, medidas fora do padrão, munck, zona rural, urgência → veículo que costuma atender (estimativa), o que ter em mãos e envio pelo WhatsApp.
- Erros: campo obrigatório vazio, NF sem número, data de coleta no passado → mensagem embaixo, nada é enviado.

## 4. Design
- Cores da logo: azul `#1f6bd6`, azul-escuro `#163a78`, marinho `#0b1628`, prata `#aeb4bd` (degradê como no "G"), gelo `#f2f5f9`.
- Figtree em todo o site (títulos 800, como as letras da logo). Mesma estrutura do Recanto: topo com foto e cartão, galeria que corre, abas, painel interativo, linha do tempo, dúvidas, contato e barra fixa do WhatsApp no celular.

## 5. Dados
- O site não guarda nada. Os formulários só montam o texto; quem envia é a pessoa, pelo WhatsApp dela. O nº da NF vai direto para o sistema atual da empresa.
- Sem cookies, sem Analytics, sem rastreador.

## 6. Plano
1. Montar o site com fotos e textos reais → conferir no navegador.
2. Conferir em celular, tablet e computador → corrigir.
3. Mostrar ao Kelvin → ajustes e perguntas ao cliente.
4. 17 verificações + aprovação → publicar (só com o "sim").

## Versão 2 (10/12/2026) · fotos melhores, mais interação, lógica de CS e CX
- Produto: cotação em 4 etapas no lugar do formulário longo e do "Monte sua cotação" (rota → carga → coleta → contato, com resumo, "falta informar" e confirmação no final); mapa de rotas reais (legendas do Instagram); "Depois da entrega" (checklist de recebimento, relatar problema, avaliar 0 a 10); assistente de atendimento (triagem guiada, sem IA, sem guardar nada).
- Dados: continua sem guardar nada; tudo vira mensagem que a pessoa envia pelo WhatsApp dela. Números novos tirados dos posts: monitoramento (31) 98804-0242 e PABX (31) 3965-3088 (confirmar).
- Design: fotos novas tiradas dos carrosséis (899 px) e dos reels da empresa (quadros de 720 a 1280 px), vídeo curto e mudo de 9 s no topo (para com "reduzir movimento"). Skills usadas: `leis-de-ux` e `customer-inquiry-intake`.

### Ajuste do Kelvin (10/12/2026)
- "O intuito não é fazer orçamentos" → objetivo: mostrar a empresa e gerar valor ao cliente. Saíram a cotação em 4 etapas, o cartão de cotação do topo e a aba "Depois da entrega". Ficaram galeria, mapa de rotas, serviços, vitrine, linha do tempo, valores, rastreio, dúvidas e atendimento guiado.
