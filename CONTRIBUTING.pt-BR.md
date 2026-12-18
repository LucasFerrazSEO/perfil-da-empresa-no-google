[English](CONTRIBUTING.md) · **Português (Brasil)**

# Como contribuir

Obrigado por ajudar a manter esta lista correta. Correções, limites que o
Google mudou, páginas oficiais novas e estudos públicos novos são
bem-vindos pelas
[Issues do GitHub](https://github.com/LucasFerrazSEO/perfil-da-empresa-no-google/issues)
ou por pull request.

## Critérios de inclusão

Um limite ou uma regra só entra na lista se puder ser lido em **fonte
oficial do Google**: a Central de Ajuda do Perfil da Empresa, a política de
contribuições do Google Maps, a documentação da API do Perfil da Empresa ou
o blog oficial do Google.

Uma recomendação só entra com fonte:

1. **diretriz do Google**, com link para a página oficial; ou
2. **estudo público** de plataforma, ferramenta ou periódico, com autor
   (empresa ou periódico), ano, amostra e link, conferido na página
   original.

Resposta de fórum, post de blog, guia de agência e estudo de agência ou
consultor de SEO não são aceitos como fonte de limite nem de
recomendação.

## Como sugerir uma mudança

Abra uma issue ou um pull request com:

- o campo;
- o limite ou a regra e o link para a página oficial;
- o que mudou e desde quando, se souber.

## Pull requests

1. Edite só o `data/campos.json`. As tabelas dos READMEs e os CSVs são
   gerados.
2. Use um `id` novo em kebab-case para campo novo. Ids existentes não
   mudam.
3. Escreva todo texto nos três idiomas (`pt`, `en`, `es`), sem o caractere
   `|`.
4. Rode `python scripts/build.py` e faça commit dos arquivos que ele
   mudar.

## Regras para as notas

- Diga o que o Google ou o estudo diz. Escreva a recomendação como "o
  Google orienta" ou "o estudo encontrou", marcando correlação como
  correlação.
- Não prometa posição, citação por IA, avaliações nem qualquer outro
  resultado.
- Sem link de afiliado, de agência ou de consultor.
