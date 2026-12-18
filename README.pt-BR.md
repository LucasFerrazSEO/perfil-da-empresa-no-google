[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# perfil-da-empresa-no-google

[![Conteúdo: CC BY 4.0](https://img.shields.io/badge/Conte%C3%BAdo-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/perfil-da-empresa-no-google/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/perfil-da-empresa-no-google/actions/workflows/validate.yml)

Lista curada dos **limites e regras do Perfil da Empresa no Google,
campo a campo**: nome, categorias, descrição, data de abertura, endereço,
área de atendimento, horário, telefone, site, links de agendamento e de
redes sociais, atributos, serviços, produtos, fotos, vídeos, posts,
perguntas e respostas, avaliações, respostas, chat, elegibilidade e
suspensão. Para cada um dos 26 campos, traz o limite ou tamanho e o
formato, o que não é permitido ou pode levar a remoção ou suspensão, como
preencher segundo as diretrizes do Google ou um estudo público com autor e
ano, o link da Central de Ajuda do Google e a data da conferência.

Criado e mantido por [Lucas Ferraz](https://lucasferraz.com), especialista em SEO e Generative Engine Optimization no Brasil, com conteúdo sob CC BY 4.0 e código sob a licença MIT. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

> **Esta lista não promete posição nem resultado.** Ela resume o que o
> Google publica. O Google muda limites e políticas sem aviso: confira a
> página da Central de Ajuda linkada antes de confiar em um número.

## Resumo rápido

| | |
|---|---|
| O que é | Lista curada dos limites e regras de cada campo do Perfil da Empresa no Google, com a orientação do Google para preencher cada um |
| Para quem | Profissionais de SEO local, agências e empresas que cuidam do próprio perfil no Brasil ou em outro país |
| Problema que resolve | Saber, antes de editar um perfil, o limite de caracteres, o formato aceito e o que pode suspender o perfil, com o link oficial |
| O que inclui | 26 campos com limite, formato, proibições, recomendações com fonte e links da Central de Ajuda em português, inglês e espanhol, a lista do que ficou de fora e o mesmo conteúdo em CSV e JSON |
| Fontes | Central de Ajuda do Google, política de contribuições do Google Maps, documentação da API do Perfil da Empresa e estudos públicos do BrightLocal (2025, 2026) e da Marketing Science (2017) |
| Idioma do conteúdo | Português do Brasil, inglês e espanhol |
| Superfícies relacionadas | Resultados locais da Busca do Google, Google Maps, AI Overviews, AI Mode, Gemini |
| Limitações | O Google muda limites sem aviso; alguns limites nem são publicados. Veja [Limitações](#limitações) |
| Licença | Conteúdo CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com), agência de SEO e GEO com sede em Belo Horizonte, que atende empresas de todo o Brasil e brasileiros com empresa em qualquer país |
| Como citar | `Cite this repository` (`CITATION.cff`), ids estáveis de campo como `descricao` ou `categorias` |

## Sumário

- [Resumo rápido](#resumo-rápido)
- [Limites por campo](#limites-por-campo)
- [Como ler cada campo](#como-ler-cada-campo)
- [Campos](#campos)
- [Avaliado e deixado de fora](#avaliado-e-deixado-de-fora)
- [Perguntas frequentes](#perguntas-frequentes)
- [Limitações](#limitações)
- [Método](#método)
- [Formatos de arquivo](#formatos-de-arquivo)
- [Repositórios relacionados](#repositórios-relacionados)
- [Como contribuir](#como-contribuir)
- [Autor](#autor)
- [Licença](#licença)

## Limites por campo

<!-- BEGIN:matrix -->
| Campo | Limite ou tamanho | Ajuda oficial |
|---|---|---|
| [Nome da empresa](#nome-da-empresa) | Sem limite de caracteres publicado pelo Google; a regra é o nome real | [ajuda](https://support.google.com/business/answer/3038177?hl=pt-BR) |
| [Categorias](#categorias) | 1 categoria principal e até 9 adicionais (10 no total) | [ajuda](https://support.google.com/business/answer/7249669?hl=pt-BR) |
| [Descrição](#descrição) | 750 caracteres | [ajuda](https://support.google.com/business/answer/3039617?hl=pt-BR) |
| [Data de abertura](#data-de-abertura) | Mês e ano; no passado ou até 1 ano no futuro | [ajuda](https://support.google.com/business/answer/9174409?hl=pt-BR) |
| [Endereço](#endereço) | Até 5 linhas de endereço (API); sem limite de caracteres publicado | [ajuda](https://support.google.com/business/answer/2853879?hl=pt-BR) |
| [Área de atendimento](#área-de-atendimento) | Até 20 áreas; limite total de cerca de 2 horas de carro a partir da sede; sem raio | [ajuda](https://support.google.com/business/answer/9157481?hl=pt-BR) |
| [Horário de funcionamento](#horário-de-funcionamento) | Sem limite numérico publicado; horário regular de atendimento ao cliente | [ajuda](https://support.google.com/business/answer/3038177?hl=pt-BR) |
| [Horário especial](#horário-especial) | Até 6 dias seguidos; cada conjunto de horas até 24 horas | [ajuda](https://support.google.com/business/answer/6303076?hl=pt-BR) |
| [Mais horários](#mais-horários) | Um conjunto por tipo de serviço; tipos disponíveis dependem da categoria | [ajuda](https://support.google.com/business/answer/9876800?hl=pt-BR) |
| [Telefone](#telefone) | 1 principal e até 2 adicionais; celular ou fixo, sem fax | [ajuda](https://support.google.com/business/answer/3039617?hl=pt-BR) |
| [Site](#site) | 1 URL; sem tamanho máximo publicado | [ajuda](https://support.google.com/business/answer/3039617?hl=pt-BR) |
| [Links de agendamento, pedido e cardápio](#links-de-agendamento-pedido-e-cardápio) | Até 10 links por categoria de link (agendamento, reserva, pedido) e 1 link de cardápio ou de serviços | [ajuda](https://support.google.com/business/answer/6218037?hl=pt-BR) |
| [Links de redes sociais](#links-de-redes-sociais) | 1 link por plataforma: Facebook, Instagram, LinkedIn, Pinterest, TikTok, X e YouTube | [ajuda](https://support.google.com/business/answer/13580646?hl=pt-BR) |
| [Atributos](#atributos) | Sem número máximo publicado; os atributos disponíveis dependem do país e da categoria | [ajuda](https://support.google.com/business/answer/9049526?hl=pt-BR) |
| [Serviços](#serviços) | Sem limite na Central de Ajuda; a API recomenda nome de até 140 caracteres e descrição de até 250, e limita a descrição do serviço estruturado a 300 | [ajuda](https://support.google.com/business/answer/9455399?hl=pt-BR) |
| [Produtos](#produtos) | Editor de produtos só nos EUA, Canadá, Reino Unido e Irlanda; limites de nome, descrição e preço não publicados na Central de Ajuda | [ajuda](https://support.google.com/business/answer/9124203?hl=pt-BR) |
| [Fotos](#fotos) | JPG ou PNG, de 10 KB a 5 MB, mínimo de 250 x 250 px, recomendado 720 x 720 px | [ajuda](https://support.google.com/business/answer/6103862?hl=pt-BR) |
| [Logotipo e foto de capa](#logotipo-e-foto-de-capa) | Mesmas regras das fotos: JPG ou PNG, de 10 KB a 5 MB, mínimo de 250 x 250 px, recomendado 720 x 720 px | [ajuda](https://support.google.com/business/answer/6103862?hl=pt-BR) |
| [Vídeos](#vídeos) | Até 30 segundos, até 75 MB, resolução de 720p ou mais | [ajuda](https://support.google.com/business/answer/6103862?hl=pt-BR) |
| [Posts (atualizações, ofertas e eventos)](#posts-atualizações-ofertas-e-eventos) | Limite de caracteres não publicado; posts com mais de 6 meses são arquivados, salvo período definido; evento sem horário dura 24 horas | [ajuda](https://support.google.com/business/answer/7342169?hl=pt-BR) |
| [Perguntas e respostas](#perguntas-e-respostas) | A API de perguntas e respostas foi descontinuada em 3 de novembro de 2025; a Central de Ajuda não publica o fim nem um substituto do recurso | [ajuda](https://developers.google.com/my-business/content/sunset-dates) |
| [Pedido de avaliações](#pedido-de-avaliações) | Sem limite de quantidade; o pedido é feito pelo link ou QR code oficial do perfil, e quem avalia precisa de Conta do Google | [ajuda](https://support.google.com/contributionpolicy/answer/7400114?hl=pt-BR) |
| [Respostas a avaliações](#respostas-a-avaliações) | Limite de caracteres não publicado; a resposta passa por análise de política, em geral em até 10 minutos e às vezes até 30 dias | [ajuda](https://support.google.com/business/answer/3474050?hl=pt-BR) |
| [Chat e mensagens](#chat-e-mensagens) | O chat e o histórico de chamadas saíram do perfil em 31 de julho de 2024; para contas elegíveis, o Google cita contato por SMS ou WhatsApp | [ajuda](https://support.google.com/business/answer/14919062?hl=en) |
| [Elegibilidade e propriedade do perfil](#elegibilidade-e-propriedade-do-perfil) | Um perfil por empresa e por local; só o dono ou um representante autorizado verifica e gerencia | [ajuda](https://support.google.com/business/answer/13763036?hl=pt-BR) |
| [Suspensão e contestação](#suspensão-e-contestação) | Uma contestação por suspensão, pela ferramenta oficial; prazo de resposta não publicado | [ajuda](https://support.google.com/business/answer/4569145?hl=pt-BR) |
<!-- END:matrix -->

## Como ler cada campo

- **Limite ou tamanho.** O número que o Google publica. Quando o Google
  não publica nenhum, a lista diz isso em vez de repetir número não
  oficial.
- **Não permitido.** O que as diretrizes e políticas do Google proíbem no
  campo, inclusive o que pode levar a remoção ou suspensão.
- **Como preencher.** Só com fonte: diretriz do Google (escrita como "o
  Google orienta") ou estudo público com autor e ano (escrito como "o
  estudo encontrou"). Campo sem recomendação com fonte fica sem
  recomendação.
- **Ajuda oficial.** A página da Central de Ajuda em português. Troque
  `hl=pt-BR` por `hl=en` ou `hl=es` no link para ler em outro idioma.
- **Categorias.** A lista completa de categorias do Perfil da Empresa em
  português, inglês e espanhol está em
  [Google-Taxonomies-EN-PT-ES](https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES).

## Campos

### Nome da empresa

<!-- BEGIN:field-nome -->
- **Limite ou tamanho:** Sem limite de caracteres publicado pelo Google; a regra é o nome real
- **Formato:** O nome como aparece de forma consistente na fachada, no site e nos impressos, e como os clientes conhecem a empresa

**Não permitido ou pode levar a remoção ou suspensão**

- Informação desnecessária no nome, que segundo o Google pode levar à suspensão do perfil
- Slogan, código de loja, símbolo de marca registrada, horário, telefone ou URL
- Informação de serviço, produto ou localização (por exemplo, o bairro) que não faz parte do nome real
- Palavras inteiras em maiúsculas que não são sigla, caracteres especiais e termos jurídicos (Ltda., S.A.) sem prova de uso real

**Como preencher (com fonte)**

- O Google orienta colocar endereço, área de atendimento, horário e categoria nos campos próprios, e não no nome (Diretriz do Google: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))
- Profissional individual pode usar título ou grau (Dr.); profissional único de uma marca usa o formato marca: nome (Diretriz do Google: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))

Ajuda oficial: [Diretrizes para representar sua empresa](https://support.google.com/business/answer/3038177?hl=pt-BR); [Editar o Perfil da Empresa](https://support.google.com/business/answer/3039617?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-nome -->

### Categorias

<!-- BEGIN:field-categorias -->
- **Limite ou tamanho:** 1 categoria principal e até 9 adicionais (10 no total)
- **Formato:** Escolhidas da lista do Google, sem criar categoria própria; a primeira é a principal

**Não permitido ou pode levar a remoção ou suspensão**

- Usar categorias só como palavra-chave ou para descrever atributos da empresa
- Usar a categoria de outra empresa que funciona dentro da sua ou que contém a sua
- Trocar a categoria principal pode exigir nova verificação; mudança significativa de categoria está entre os motivos de suspensão por mudança de identidade

**Como preencher (com fonte)**

- O Google orienta usar o menor número de categorias possível, a mais específica que represente o negócio principal, e testar a frase esta empresa É um, e não TEM um (Diretriz do Google: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))
- O Google orienta não escolher uma categoria para cada produto ou serviço; esses itens vão nos campos de serviços e produtos (Diretriz do Google: [Categorias do Perfil da Empresa](https://support.google.com/business/answer/7249669?hl=pt-BR))
- O estudo de categorias adicionais do BrightLocal (2025, 1.050 locais) encontrou posição média no mapa de 7,6 nos perfis sem categorias adicionais e de 5,9 nos que usavam quatro, com variação por setor; é correlação, não prova de causa (Estudo público: [BrightLocal, additional GBP categories study, 2025](https://brightlocal.com/research/study-do-additional-gbp-categories-boost-local-rankings/))

Ajuda oficial: [Categorias do Perfil da Empresa](https://support.google.com/business/answer/7249669?hl=pt-BR); [Editar o Perfil da Empresa](https://support.google.com/business/answer/3039617?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-categorias -->

### Descrição

<!-- BEGIN:field-descricao -->
- **Limite ou tamanho:** 750 caracteres
- **Formato:** Texto simples, sem URL nem HTML, exibido como texto da própria empresa

**Não permitido ou pode levar a remoção ou suspensão**

- Links de qualquer tipo
- Foco em promoções, preços e vendas (o exemplo oficial em português é Melhor pão de queijo da cidade por R$ 5)
- Conteúdo de baixa qualidade, irrelevante ou que distrai, como erro de ortografia, uso exagerado de caracteres e texto sem sentido

**Como preencher (com fonte)**

- O Google orienta descrever o que a empresa oferece, o que a diferencia, há quanto tempo está no mercado e a missão, com foco no negócio e não em promoções (Diretriz do Google: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))

Ajuda oficial: [Editar o Perfil da Empresa](https://support.google.com/business/answer/3039617?hl=pt-BR); [Diretrizes para representar sua empresa](https://support.google.com/business/answer/3038177?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-descricao -->

### Data de abertura

<!-- BEGIN:field-data-de-abertura -->
- **Limite ou tamanho:** Mês e ano; no passado ou até 1 ano no futuro
- **Formato:** Perfil com data futura aparece no Google 90 dias antes; depois de aberto, recebe a marca de recém-inaugurado por 90 dias

**Não permitido ou pode levar a remoção ou suspensão**

- Data incorreta. Até a abertura, os usuários não podem sugerir edições nem publicar avaliações ou fotos

**Como preencher (com fonte)**

Não foi encontrada recomendação com fonte para este campo, então nenhuma é dada.

Ajuda oficial: [Data de abertura](https://support.google.com/business/answer/9174409?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-data-de-abertura -->

### Endereço

<!-- BEGIN:field-endereco -->
- **Limite ou tamanho:** Até 5 linhas de endereço (API); sem limite de caracteres publicado
- **Formato:** Endereço completo e oficial, com prédio, sala e andar; sem número na rua, marcar o pino no mapa

**Não permitido ou pode levar a remoção ou suspensão**

- Caixa postal ou caixa de correio remota (perfil com caixa postal é suspenso)
- Escritório virtual sem operação no local; coworking só com placa, atendimento e equipe próprios no horário informado
- URL ou palavra-chave nas linhas de endereço
- Mudar de local renomeando o perfil, quando a identidade do negócio está ligada ao local: o certo é marcar o perfil como fechado e criar outro

**Como preencher (com fonte)**

- O Google orienta usar um endereço preciso e exato, só com o que faz parte do endereço oficial, e mencionar esquina ou ponto de referência só quando o endereço oficial não localiza (Diretriz do Google: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))

Ajuda oficial: [Editar o endereço](https://support.google.com/business/answer/2853879?hl=pt-BR); [Visão geral das políticas do Perfil da Empresa](https://support.google.com/business/answer/13762416?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-endereco -->

### Área de atendimento

<!-- BEGIN:field-area-de-atendimento -->
- **Limite ou tamanho:** Até 20 áreas; limite total de cerca de 2 horas de carro a partir da sede; sem raio
- **Formato:** Cidades, CEPs ou outras áreas; edição aprovada leva até 48 horas

**Não permitido ou pode levar a remoção ou suspensão**

- Raio de distância em volta da empresa (áreas antigas em raio não podem ser editadas)
- Mostrar o endereço quando a empresa não atende clientes nele
- Negócio com restrição de idade (álcool, cannabis, armas) só como área de atendimento, sem fachada

**Como preencher (com fonte)**

- O Google orienta ocultar o endereço quando a empresa vai até o cliente e não o recebe no local, e ser o mais específico e exato possível nas áreas (Diretriz do Google: [Gerenciar a área de cobertura](https://support.google.com/business/answer/9157481?hl=pt-BR))

Ajuda oficial: [Gerenciar a área de cobertura](https://support.google.com/business/answer/9157481?hl=pt-BR); [Diretrizes para representar sua empresa](https://support.google.com/business/answer/3038177?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-area-de-atendimento -->

### Horário de funcionamento

<!-- BEGIN:field-horario -->
- **Limite ou tamanho:** Sem limite numérico publicado; horário regular de atendimento ao cliente
- **Formato:** Horário em que a empresa atende clientes; o horário sazonal vigente pode ser usado como regular

**Não permitido ou pode levar a remoção ou suspensão**

- Informar horário em negócio cujo horário varia por atividade ou que só atende com hora marcada (hotéis, escolas, cinemas, locais de eventos, entre os exemplos oficiais)
- Horário no nome da empresa

**Como preencher (com fonte)**

- O Google traz regras por setor: banco informa o horário do saguão, posto o das bombas e restaurante o do salão, e departamentos têm horário no próprio perfil (Diretriz do Google: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))

Ajuda oficial: [Diretrizes para representar sua empresa](https://support.google.com/business/answer/3038177?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-horario -->

### Horário especial

<!-- BEGIN:field-horario-especial -->
- **Limite ou tamanho:** Até 6 dias seguidos; cada conjunto de horas até 24 horas
- **Formato:** Para feriados, eventos e fechamentos curtos; só aparece quando o perfil está aberto com horário principal

**Não permitido ou pode levar a remoção ou suspensão**

- Usar horário especial para fechamento de 7 dias ou mais, ou por prazo incerto: nesse caso, marcar como temporariamente fechado

**Como preencher (com fonte)**

- O Google orienta confirmar o horário dos feriados oficiais, mesmo quando é igual ao regular (Diretriz do Google: [Definir horário especial](https://support.google.com/business/answer/6303076?hl=pt-BR))

Ajuda oficial: [Definir horário especial](https://support.google.com/business/answer/6303076?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-horario-especial -->

### Mais horários

<!-- BEGIN:field-mais-horarios -->
- **Limite ou tamanho:** Um conjunto por tipo de serviço; tipos disponíveis dependem da categoria
- **Formato:** Horário de serviços específicos (entrega, retirada, drive-thru, happy hour); só aparece depois do horário regular

**Não permitido ou pode levar a remoção ou suspensão**

- Não há vedação própria publicada; valem as diretrizes gerais de informação exata

**Como preencher (com fonte)**

- O Google orienta que, em geral, mais horários sejam um subconjunto do horário principal (Diretriz do Google: [Mais horários](https://support.google.com/business/answer/9876800?hl=pt-BR))

Ajuda oficial: [Mais horários](https://support.google.com/business/answer/9876800?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-mais-horarios -->

### Telefone

<!-- BEGIN:field-telefone -->
- **Limite ou tamanho:** 1 principal e até 2 adicionais; celular ou fixo, sem fax
- **Formato:** Número sob controle direto da empresa, que ligue para o local o mais diretamente possível

**Não permitido ou pode levar a remoção ou suspensão**

- Número que redireciona para outro que não seja da empresa, inclusive para redes sociais
- Número de tarifa especial (premium), qualquer que seja o valor cobrado
- Telefone no nome da empresa

**Como preencher (com fonte)**

- O Google orienta usar um número local em vez do número de uma central de atendimento, sempre que possível (Diretriz do Google: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))

Ajuda oficial: [Editar o Perfil da Empresa](https://support.google.com/business/answer/3039617?hl=pt-BR); [Diretrizes para representar sua empresa](https://support.google.com/business/answer/3038177?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-telefone -->

### Site

<!-- BEGIN:field-site -->
- **Limite ou tamanho:** 1 URL; sem tamanho máximo publicado
- **Formato:** URL completo, com http:// ou https://

**Não permitido ou pode levar a remoção ou suspensão**

- URL que redireciona para página que não é da empresa, inclusive para redes sociais
- Site cujo conteúdo não é da empresa nem gerenciado por ela

**Como preencher (com fonte)**

- A documentação do Google orienta usar a URL que representa aquele local, e não um site genérico da marca ou de todas as unidades (Diretriz do Google: [Business Information API, accounts.locations](https://developers.google.com/my-business/reference/businessinformation/rest/v1/accounts.locations))
- O Google orienta confirmar que o Googlebot não está bloqueado no site (Diretriz do Google: [Editar o Perfil da Empresa](https://support.google.com/business/answer/3039617?hl=pt-BR))

Ajuda oficial: [Editar o Perfil da Empresa](https://support.google.com/business/answer/3039617?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-site -->

### Links de agendamento, pedido e cardápio

<!-- BEGIN:field-links-de-acao -->
- **Limite ou tamanho:** Até 10 links por categoria de link (agendamento, reserva, pedido) e 1 link de cardápio ou de serviços
- **Formato:** Um dos links pode ser marcado como preferido da empresa; links de terceiros podem aparecer sozinhos e podem ser ocultados

**Não permitido ou pode levar a remoção ou suspensão**

- Link de cardápio que leva direto a serviço de pedido ou entrega de terceiros
- Cardápio de amostra só com itens populares

**Como preencher (com fonte)**

Não foi encontrada recomendação com fonte para este campo, então nenhuma é dada.

Ajuda oficial: [Links de empresas locais](https://support.google.com/business/answer/6218037?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-links-de-acao -->

### Links de redes sociais

<!-- BEGIN:field-redes-sociais -->
- **Limite ou tamanho:** 1 link por plataforma: Facebook, Instagram, LinkedIn, Pinterest, TikTok, X e YouTube
- **Formato:** Recurso disponível só em algumas regiões

**Não permitido ou pode levar a remoção ou suspensão**

- Perfil de rede social que não é da empresa

**Como preencher (com fonte)**

Não foi encontrada recomendação com fonte para este campo, então nenhuma é dada.

Ajuda oficial: [Adicionar links de redes sociais](https://support.google.com/business/answer/13580646?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-redes-sociais -->

### Atributos

<!-- BEGIN:field-atributos -->
- **Limite ou tamanho:** Sem número máximo publicado; os atributos disponíveis dependem do país e da categoria
- **Formato:** Fatuais (acessibilidade, área externa) a empresa edita; subjetivos vêm das respostas de clientes; os de identidade a empresa escolhe incluir ou retirar

**Não permitido ou pode levar a remoção ou suspensão**

- Marcar atributo que não é verdadeiro no local; franquia não pode se declarar pequena empresa

**Como preencher (com fonte)**

- O Google dá critérios para acessibilidade: entrada com pelo menos 1 metro de largura e sem degrau (ou com rampa), e não marcar sim se só há porta giratória (Diretriz do Google: [Atributos do Perfil da Empresa](https://support.google.com/business/answer/9049526?hl=pt-BR))

Ajuda oficial: [Atributos do Perfil da Empresa](https://support.google.com/business/answer/9049526?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-atributos -->

### Serviços

<!-- BEGIN:field-servicos -->
- **Limite ou tamanho:** Sem limite na Central de Ajuda; a API recomenda nome de até 140 caracteres e descrição de até 250, e limita a descrição do serviço estruturado a 300
- **Formato:** Serviços sugeridos pela categoria ou personalizados, agrupáveis, com preço e descrição opcionais; disponível em algumas categorias

**Não permitido ou pode levar a remoção ou suspensão**

- Palavrão, texto sem sentido, dado pessoal, preço ou telefone no nome do serviço personalizado (serviço que viola a política é rejeitado automaticamente)

**Como preencher (com fonte)**

- O Google orienta escolher primeiro os serviços sugeridos para a categoria e criar um personalizado só quando o serviço não está na lista; o preço vai no campo de preço, nunca no nome (Diretriz do Google: [Adicionar ou editar serviços](https://support.google.com/business/answer/9455399?hl=pt-BR))

Ajuda oficial: [Adicionar ou editar serviços](https://support.google.com/business/answer/9455399?hl=pt-BR); [Business Information API (ServiceItem)](https://developers.google.com/my-business/reference/businessinformation/rest/v1/accounts.locations). Conferido em: 2026-12-18.
<!-- END:field-servicos -->

### Produtos

<!-- BEGIN:field-produtos -->
- **Limite ou tamanho:** Editor de produtos só nos EUA, Canadá, Reino Unido e Irlanda; limites de nome, descrição e preço não publicados na Central de Ajuda
- **Formato:** Formulário com campos e imagens do produto, ou o app Local Inventory ligado ao ponto de venda

**Não permitido ou pode levar a remoção ou suspensão**

- Produtos e serviços regulados pela política de anúncios do Shopping, como álcool, tabaco, jogos de azar, serviços financeiros, medicamentos, suplementos não aprovados e dispositivos médicos
- Enviar produto que viola a política pode levar à remoção do catálogo inteiro, inclusive dos produtos regulares

**Como preencher (com fonte)**

Não foi encontrada recomendação com fonte para este campo, então nenhuma é dada.

Ajuda oficial: [Editor de produtos](https://support.google.com/business/answer/9124203?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-produtos -->

### Fotos

<!-- BEGIN:field-fotos -->
- **Limite ou tamanho:** JPG ou PNG, de 10 KB a 5 MB, mínimo de 250 x 250 px, recomendado 720 x 720 px
- **Formato:** Aparecem depois da verificação do perfil, em geral em 24 a 48 horas; status pendente, não aprovada ou ativa

**Não permitido ou pode levar a remoção ou suspensão**

- Mídia de baixa qualidade, que pode ser removida sem direito a contestação
- Captura de tela, banco de imagens, GIF, colagem, foto muito editada ou manipulada, imagem criada por terceiros, borda ou texto colado
- Conteúdo proibido pela política de contribuições do Google Maps

**Como preencher (com fonte)**

- O Google orienta fotos reais do próprio local, nítidas, bem iluminadas e sem filtro exagerado, que representem a realidade (Diretriz do Google: [Adicionar ou remover fotos e vídeos](https://support.google.com/business/answer/6103862?hl=pt-BR))
- A página de dicas de fotos do Google sugere pelo menos três boas fotos de cada tipo, como fachada, interior, produtos, equipe e trabalho em andamento (Diretriz do Google: [Dicas de fotos para o Perfil da Empresa](https://support.google.com/business/answer/6123536?hl=en))

Ajuda oficial: [Adicionar ou remover fotos e vídeos](https://support.google.com/business/answer/6103862?hl=pt-BR); [Requisitos de qualidade de fotos e vídeos](https://support.google.com/contributionpolicy/answer/7411351?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-fotos -->

### Logotipo e foto de capa

<!-- BEGIN:field-logotipo-e-capa -->
- **Limite ou tamanho:** Mesmas regras das fotos: JPG ou PNG, de 10 KB a 5 MB, mínimo de 250 x 250 px, recomendado 720 x 720 px
- **Formato:** O logotipo só aparece com nome, endereço válido, categorias, telefone e horário preenchidos; a capa escolhida não tem garantia de ser a primeira imagem

**Não permitido ou pode levar a remoção ou suspensão**

- Sem vedação própria publicada; valem as regras de qualidade das fotos, e uma capa de baixa qualidade pode ser trocada por foto enviada por usuário

**Como preencher (com fonte)**

Não foi encontrada recomendação com fonte para este campo, então nenhuma é dada.

Ajuda oficial: [Adicionar ou remover fotos e vídeos](https://support.google.com/business/answer/6103862?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-logotipo-e-capa -->

### Vídeos

<!-- BEGIN:field-videos -->
- **Limite ou tamanho:** Até 30 segundos, até 75 MB, resolução de 720p ou mais
- **Formato:** Formato de arquivo aceito não publicado na Central de Ajuda

**Não permitido ou pode levar a remoção ou suspensão**

- Vídeo tremido, fora de foco ou corrompido, e o que viola a política de conteúdo

**Como preencher (com fonte)**

Não foi encontrada recomendação com fonte para este campo, então nenhuma é dada.

Ajuda oficial: [Adicionar ou remover fotos e vídeos](https://support.google.com/business/answer/6103862?hl=pt-BR); [Requisitos de qualidade de fotos e vídeos](https://support.google.com/contributionpolicy/answer/7411351?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-videos -->

### Posts (atualizações, ofertas e eventos)

<!-- BEGIN:field-posts -->
- **Limite ou tamanho:** Limite de caracteres não publicado; posts com mais de 6 meses são arquivados, salvo período definido; evento sem horário dura 24 horas
- **Formato:** Atualização com texto, foto, vídeo e botão; oferta exige título, datas e horário; evento exige título, datas e horário de início e fim; dá para agendar e repetir

**Não permitido ou pode levar a remoção ou suspensão**

- Telefone, e-mail ou perfil de rede social no texto que não possa ser ligado à empresa (o post pode ser rejeitado)
- Conteúdo sobre produtos de setores regulados (álcool, tabaco, medicamentos, dispositivos médicos, jogos de azar, armas, serviços financeiros e outros), mesmo quando a empresa pode publicar
- Hotéis não podem criar posts de oferta nem mencionar promoção ou desconto
- Link para malware, phishing ou pornografia, conteúdo sexual e linguagem ofensiva

**Como preencher (com fonte)**

- O Google orienta usar o botão Ligar agora, que leva ao telefone verificado, em vez de escrever o número no texto (Diretriz do Google: [Políticas de conteúdo do Perfil da Empresa](https://support.google.com/business/answer/10693375?hl=pt-BR))
- O Google orienta título descritivo, datas completas, texto profissional sem caracteres que não acrescentam nada, e botão que leve a um site onde a ação pode ser concluída (Diretriz do Google: [Criar posts no Perfil da Empresa](https://support.google.com/business/answer/7342169?hl=pt-BR))

Ajuda oficial: [Criar posts no Perfil da Empresa](https://support.google.com/business/answer/7342169?hl=pt-BR); [Políticas de conteúdo do Perfil da Empresa](https://support.google.com/business/answer/10693375?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-posts -->

### Perguntas e respostas

<!-- BEGIN:field-perguntas-e-respostas -->
- **Limite ou tamanho:** A API de perguntas e respostas foi descontinuada em 3 de novembro de 2025; a Central de Ajuda não publica o fim nem um substituto do recurso
- **Formato:** O Google informou estar atualizando a funcionalidade e a experiência de perguntas e respostas; não é mais possível ler nem publicar perguntas pela API

**Não permitido ou pode levar a remoção ou suspensão**

- Valia a política de contribuições do Google Maps; sem regra nova publicada

**Como preencher (com fonte)**

Não foi encontrada recomendação com fonte para este campo, então nenhuma é dada.

Ajuda oficial: [Datas de desativação das APIs do Perfil da Empresa](https://developers.google.com/my-business/content/sunset-dates); [Changelog da API de perguntas e respostas](https://developers.google.com/my-business/content/qanda/change-log). Conferido em: 2026-12-18.
<!-- END:field-perguntas-e-respostas -->

### Pedido de avaliações

<!-- BEGIN:field-avaliacoes -->
- **Limite ou tamanho:** Sem limite de quantidade; o pedido é feito pelo link ou QR code oficial do perfil, e quem avalia precisa de Conta do Google
- **Formato:** Link ou QR code gerado no Perfil da Empresa (o QR code só no navegador do computador), para enviar por e-mail, WhatsApp, redes, comprovante ou expor na loja

**Não permitido ou pode levar a remoção ou suspensão**

- Oferecer incentivo (pagamento, desconto, brinde, serviço grátis) em troca de avaliação ou da remoção de avaliação negativa
- Desencorajar avaliação negativa ou pedir avaliação só a clientes satisfeitos
- Exigir ou pressionar a avaliação no local, pedir conteúdo específico ou dar à equipe meta de número de avaliações
- Avaliação com conflito de interesse (funcionário, ex-funcionário, parente, concorrente) ou postada em várias contas
- A sanção inclui bloquear novas avaliações por um período, despublicar avaliações e exibir aviso público de que avaliações falsas foram removidas

**Como preencher (com fonte)**

- O Google permite pedir e incentivar avaliações que representem uma experiência real, sem oferecer nada em troca, e lembra que um conjunto com avaliações positivas e negativas parece mais confiável (Diretriz do Google: [Dicas para receber e responder avaliações](https://support.google.com/business/answer/3474122?hl=pt-BR))
- A pesquisa de consumidores do BrightLocal (2026, 1.002 adultos nos EUA, opinião declarada) encontrou que 74% procuram avaliações escritas nos últimos três meses (Estudo público: [BrightLocal, Local Consumer Review Survey 2026](https://www.brightlocal.com/research/local-consumer-review-survey/))

Ajuda oficial: [Conteúdo proibido e restrito (Google Maps)](https://support.google.com/contributionpolicy/answer/7400114?hl=pt-BR); [Pedir avaliações com link ou QR code](https://support.google.com/business/answer/16816815?hl=pt-BR); [Restrições por engajamento falso](https://support.google.com/business/answer/14114287?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-avaliacoes -->

### Respostas a avaliações

<!-- BEGIN:field-respostas-a-avaliacoes -->
- **Limite ou tamanho:** Limite de caracteres não publicado; a resposta passa por análise de política, em geral em até 10 minutos e às vezes até 30 dias
- **Formato:** Resposta pública, em nome da empresa, só com o perfil verificado; o autor é avisado e pode mudar a avaliação; a resposta pode ser editada

**Não permitido ou pode levar a remoção ou suspensão**

- Expor dados privados do cliente ou atacar quem avaliou; valem as políticas de conteúdo

**Como preencher (com fonte)**

- O Google orienta respostas curtas, simples e personalizadas, sem tom de venda nem oferta, em tempo hábil e, nas negativas, admitir o erro e levar a conversa para o contato direto (Diretriz do Google: [Dicas para receber e responder avaliações](https://support.google.com/business/answer/3474122?hl=pt-BR))
- A pesquisa de consumidores do BrightLocal (2026, 1.002 adultos nos EUA, opinião declarada) encontrou que 89% esperam que o dono responda às avaliações (Estudo público: [BrightLocal, Local Consumer Review Survey 2026](https://www.brightlocal.com/research/local-consumer-review-survey/))
- Um estudo da Marketing Science (2017) com hotéis no TripAdvisor encontrou que, depois de começarem a responder, eles receberam em média cerca de 0,12 estrela a mais e 12% mais avaliações; não é dado do Google (Estudo público: [Marketing Science, vol. 36, n. 5, 2017](https://pubsonline.informs.org/doi/10.1287/mksc.2017.1043))

Ajuda oficial: [Ler e responder avaliações](https://support.google.com/business/answer/3474050?hl=pt-BR); [Dicas para receber e responder avaliações](https://support.google.com/business/answer/3474122?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-respostas-a-avaliacoes -->

### Chat e mensagens

<!-- BEGIN:field-mensagens -->
- **Limite ou tamanho:** O chat e o histórico de chamadas saíram do perfil em 31 de julho de 2024; para contas elegíveis, o Google cita contato por SMS ou WhatsApp
- **Formato:** Novas conversas foram bloqueadas em 15 de julho de 2024; o pedido de orçamento pelo chat também saiu

**Não permitido ou pode levar a remoção ou suspensão**

- Sem regra própria em vigor, porque o recurso saiu

**Como preencher (com fonte)**

Não foi encontrada recomendação com fonte para este campo, então nenhuma é dada.

Ajuda oficial: [Fim do chat e do histórico de chamadas](https://support.google.com/business/answer/14919062?hl=en). Conferido em: 2026-12-18.
<!-- END:field-mensagens -->

### Elegibilidade e propriedade do perfil

<!-- BEGIN:field-elegibilidade-e-representacao -->
- **Limite ou tamanho:** Um perfil por empresa e por local; só o dono ou um representante autorizado verifica e gerencia
- **Formato:** A empresa precisa ter contato presencial com clientes no horário informado, no endereço ou indo até eles

**Não permitido ou pode levar a remoção ou suspensão**

- Não elegíveis: imóvel para alugar ou vender, empresa só online, gerador de leads, marca ou organização sem local, aula ou reunião em local sem autoridade para representá-lo
- Representante (inclusive agência de SEO) que reivindica o perfil sem consentimento expresso do dono, faz alegação falsa ou não transfere a propriedade quando o dono pede: pode levar à suspensão do perfil e da conta
- Motivos de suspensão citados pelo Google: conta sem boa situação, padrão de violações, empresa que não existe no local, caixa postal, mudança de identidade e mudança de local sem perfil novo

**Como preencher (com fonte)**

- O Google orienta o representante a manter o dono informado, usar o telefone e o site oficiais da empresa e transferir a propriedade assim que o dono pedir (Diretriz do Google: [Qualificação e propriedade do Perfil da Empresa](https://support.google.com/business/answer/13763036?hl=pt-BR))

Ajuda oficial: [Qualificação e propriedade do Perfil da Empresa](https://support.google.com/business/answer/13763036?hl=pt-BR); [Visão geral das políticas do Perfil da Empresa](https://support.google.com/business/answer/13762416?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-elegibilidade-e-representacao -->

### Suspensão e contestação

<!-- BEGIN:field-suspensao-e-contestacao -->
- **Limite ou tamanho:** Uma contestação por suspensão, pela ferramenta oficial; prazo de resposta não publicado
- **Formato:** Provas com nome e endereço iguais aos do perfil: registro oficial, licença comercial, certidão fiscal ou conta de consumo; conta do Google restrita é contestada antes

**Não permitido ou pode levar a remoção ou suspensão**

- Criar um perfil novo para a mesma empresa enquanto a original está suspensa

**Como preencher (com fonte)**

- O Google orienta corrigir o que violou as diretrizes e enviar a contestação uma única vez, com documentos que comprovem nome e endereço do perfil (Diretriz do Google: [Perfis suspensos e contestação](https://support.google.com/business/answer/4569145?hl=pt-BR))

Ajuda oficial: [Perfis suspensos e contestação](https://support.google.com/business/answer/4569145?hl=pt-BR). Conferido em: 2026-12-18.
<!-- END:field-suspensao-e-contestacao -->

## Avaliado e deixado de fora

Limites, recursos e fontes pesquisados que não entraram na lista, com o motivo.

<!-- BEGIN:excluded -->
| Campo ou fonte | Por que ficou de fora |
|---|---|
| Limite de caracteres do nome | O Google não publica limite na Central de Ajuda nem na API. O número que circula vem de fórum de comunidade, que não é fonte oficial. |
| Limite de caracteres de posts e de respostas a avaliações | Não aparece na Central de Ajuda nem na referência da API. Os números citados em guias de terceiros não foram confirmados em fonte oficial. |
| Limites de produtos (nome, descrição, preço, foto) | A página do Editor de produtos não declara limites, e o recurso não está disponível no Brasil. Os limites do Merchant Center são de outro produto. |
| Substituto das perguntas e respostas | A ligação entre o fim das perguntas e respostas e o recurso de perguntas com Gemini no Maps vem de imprensa e de terceiros. O anúncio oficial do Google não faz essa ligação. |
| Mensagens por SMS ou WhatsApp | Citadas na página sobre o fim do chat para contas elegíveis, mas as condições de elegibilidade não foram abertas em fonte oficial. |
| Pesquisa de fatores de ranqueamento local de 2026 | É opinião de especialistas, não medição, e é conduzida por uma empresa que vende serviço de SEO local. A lista só usa diretriz do Google ou estudo público de plataforma ou periódico. |
| Estudos de ferramentas citados só em resultado de busca | Estudos sobre contagem de avaliações, taxa de resposta e volume de perfis apareceram em busca, mas a página original não foi aberta e conferida. |
| Limite de horários por dia, de serviços e de atributos | Nenhuma página oficial lida traz número máximo. |
<!-- END:excluded -->

## Perguntas frequentes

**Preencher todos os campos melhora a posição?**
Esta lista não afirma isso. O Google diz que as categorias escolhidas
afetam a classificação local, e os estudos citados mostram correlação,
não causa. Nenhum campo é garantia de posição.

**Perguntas e respostas ainda existem?**
O Google descontinuou a API de perguntas e respostas em 3 de novembro de
2025 e disse que estava atualizando o recurso. A Central de Ajuda não
publica data de fim nem substituto do recurso em si.

**Posso pedir avaliações aos clientes?**
Sim, a todos, com o link ou o QR code oficial, sem incentivo e sem pedir
só aos satisfeitos. Profissões regulamentadas no Brasil seguem também as
regras do conselho, reunidas em
[publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas).

**Posso usar esta lista com meus clientes?**
Sim, inclusive comercialmente, desde que cite a fonte (CC BY 4.0).

## Limitações

- O Google muda limites, recursos e políticas sem aviso. Cada campo traz
  a data da conferência.
- Alguns limites não são publicados pelo Google (nome, posts, respostas,
  produtos). A lista os deixa em branco em vez de repetir número não
  oficial.
- As páginas da Central de Ajuda em português trazem aviso de que podem
  ter tradução automática. Os números foram conferidos na versão em
  inglês.
- As recomendações de estudos são correlação ou pesquisa de opinião, como
  cada uma informa. Nenhuma é promessa de posição ou resultado.
- Recursos variam por país e categoria (produtos, links de redes, alguns
  atributos e links).

## Método

1. Cada campo foi lido na Central de Ajuda do Google, em português e em
   inglês, e na referência da API do Perfil da Empresa quando a Central
   não trazia o limite. Fóruns e blogs serviram só para achar a página
   oficial, nunca como fonte de limite.
2. Recomendação só entrou com fonte: diretriz do Google ou estudo público
   de plataforma ou periódico, com ano e amostra, conferido na página
   original. Estudos de agências ou consultores de SEO não foram usados.
3. O que não pôde ser confirmado está em
   [Avaliado e deixado de fora](#avaliado-e-deixado-de-fora).

Última conferência: 2026-12-18.

## Formatos de arquivo

| Arquivo | O que contém |
|---|---|
| [`data/campos.json`](data/campos.json) | Fonte única da lista: campos, limites, proibições, recomendações com fonte, links de ajuda e o que ficou de fora, em português, inglês e espanhol |
| [`data/campos.csv`](data/campos.csv) | Uma linha por campo, gerada do JSON, para planilhas |
| [`data/recomendacoes.csv`](data/recomendacoes.csv) | Uma linha por recomendação, com tipo de fonte, fonte e link |
| [`scripts/build.py`](scripts/build.py) | Valida o JSON e gera os CSVs e as tabelas dos três READMEs. Só biblioteca padrão do Python |

Para mudar a lista, edite o JSON e rode:

```
python scripts/build.py
```

O GitHub Actions roda `python scripts/build.py --check` a cada push e
pull request, e falha se os CSVs ou os READMEs estiverem desatualizados.

## Repositórios relacionados

Outros repositórios abertos do mesmo autor:

- [Google-Taxonomies-EN-PT-ES](https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES): Categorias do Perfil da Empresa em português, inglês e espanhol, com os mesmos ids, para escolher a categoria principal e as adicionais.
- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): Diretórios brasileiros para SEO local e citações de NAP, para manter nome, endereço e telefone iguais fora do Google.
- [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas): Regras de publicidade dos conselhos profissionais brasileiros para o perfil, as avaliações e os posts de profissões regulamentadas.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): Modelos de JSON-LD para empresas locais brasileiras, para alinhar os dados do site com os do perfil.

## Como contribuir

Correções, limites que o Google mudou e páginas oficiais novas são bem-vindos. Veja [CONTRIBUTING.pt-BR.md](CONTRIBUTING.pt-BR.md) para os critérios e o formato.

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, desenvolvimento de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

O conteúdo da lista (tabelas, notas, CSV e JSON) está sob
[Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt_BR),
veja [LICENSE](LICENSE). O script está sob a licença MIT, veja
[LICENSE-CODE](LICENSE-CODE). Google, Perfil da Empresa no Google e Google
Maps são marcas do Google LLC; esta lista é independente e não tem
endosso do Google.
