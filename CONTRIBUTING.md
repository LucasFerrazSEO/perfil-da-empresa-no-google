**English** · [Português (Brasil)](CONTRIBUTING.pt-BR.md)

# Contributing

Thanks for helping keep this list accurate. Corrections, limits Google
changed, new official pages and new public studies are welcome through
[GitHub Issues](https://github.com/LucasFerrazSEO/perfil-da-empresa-no-google/issues)
or a pull request.

## Inclusion criteria

A limit or a rule enters the list only if it can be read in an **official
Google source**: the Google Business Profile Help Center, the Google Maps
contribution policy, the Business Profile API documentation or Google's
official blog.

A recommendation enters only with a source:

1. a **Google guideline**, linked to the official page; or
2. a **public study** by a platform, tool or journal, with author
   (company or journal), year, sample and link, checked on the original
   page.

Forum answers, blog posts, agency guides and studies by SEO agencies or
consultants are not accepted as the source of a limit or a
recommendation.

## How to suggest a change

Open an issue or a pull request with:

- the field;
- the limit or rule and the link to the official page;
- what changed and since when, if you know.

## Pull requests

1. Edit only `data/campos.json`. The README tables and the CSVs are
   generated.
2. Use a new kebab-case `id` for a new field. Existing ids do not change.
3. Write every text in all three languages (`pt`, `en`, `es`), with no `|`
   character.
4. Run `python scripts/build.py` and commit the files it changes.

## Rules for notes

- Say what Google or the study says. Write recommendations as "Google
  says" or "the study found", with correlations marked as such.
- Do not promise rankings, AI citation, reviews or any other result.
- No affiliate, agency or consultant links.
