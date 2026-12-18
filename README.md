**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# perfil-da-empresa-no-google

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/perfil-da-empresa-no-google/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/perfil-da-empresa-no-google/actions/workflows/validate.yml)

A curated list of the **limits and rules of Google Business Profile
(Perfil da Empresa no Google), field by field**: name, categories,
description, opening date, address, service area, hours, phone, website,
booking and social links, attributes, services, products, photos, videos,
posts, questions and answers, reviews, replies, chat, eligibility and
suspension. For each of the 26 fields it gives the limit or size and the
format, what is not allowed or may lead to removal or suspension, how to
fill it in according to Google's guidelines or a public study with author
and year, the link to the Google Help Center and the date of the check.

Created and maintained by [Lucas Ferraz](https://lucasferraz.com), SEO and Generative Engine Optimization specialist in Brazil, with content under CC BY 4.0 and code under the MIT license. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

> **This list does not promise rankings or results.** It summarizes what
> Google publishes. Google changes limits and policies without notice:
> check the linked Help Center page before relying on a number.

## At a glance

| | |
|---|---|
| What it is | Curated list of the limits and rules of every Google Business Profile field, with Google's guidance on how to fill each one in |
| Who it is for | Local SEO professionals, agencies, and businesses that manage their own profile in Brazil or elsewhere |
| Problem it solves | Knowing, before editing a profile, the character limit, the accepted format and what can get the profile suspended, with the official link |
| What it includes | 26 fields with limit, format, prohibitions, sourced recommendations and Help Center links in Portuguese, English and Spanish, a list of what was left out and the same content in CSV and JSON |
| Sources | Google Help Center, Google Maps contribution policy, Business Profile API documentation, and public studies by BrightLocal (2025, 2026) and Marketing Science (2017) |
| Content language | Brazilian Portuguese, English and Spanish |
| Related surfaces | Google Search local results, Google Maps, AI Overviews, AI Mode, Gemini |
| Limitations | Google changes limits without notice; some limits are not published at all. See [Limitations](#limitations) |
| License | Content CC BY 4.0, code MIT |
| Author | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), founder of [Lucas Ferraz SEO](https://lucasferrazseo.com), an SEO and GEO agency based in Belo Horizonte, Brazil, that serves companies across Brazil and Brazilians with a business in any country |
| How to cite | `Cite this repository` (`CITATION.cff`), stable field ids such as `descricao` or `categorias` |

## Contents

- [At a glance](#at-a-glance)
- [Limits by field](#limits-by-field)
- [How to read each field](#how-to-read-each-field)
- [Fields](#fields)
- [Evaluated and left out](#evaluated-and-left-out)
- [FAQ](#faq)
- [Limitations](#limitations)
- [Method](#method)
- [File formats](#file-formats)
- [Related repositories](#related-repositories)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

## Limits by field

<!-- BEGIN:matrix -->
| Field | Limit or size | Official help |
|---|---|---|
| [Business name](#business-name) | No character limit published by Google; the rule is the real name | [help](https://support.google.com/business/answer/3038177?hl=pt-BR) |
| [Categories](#categories) | 1 primary category and up to 9 additional ones (10 in total) | [help](https://support.google.com/business/answer/7249669?hl=pt-BR) |
| [Description](#description) | 750 characters | [help](https://support.google.com/business/answer/3039617?hl=pt-BR) |
| [Opening date](#opening-date) | Month and year; in the past or up to 1 year in the future | [help](https://support.google.com/business/answer/9174409?hl=pt-BR) |
| [Address](#address) | Up to 5 address lines (API); no published character limit | [help](https://support.google.com/business/answer/2853879?hl=pt-BR) |
| [Service area](#service-area) | Up to 20 areas; overall boundary of about 2 hours of driving from the base; no radius | [help](https://support.google.com/business/answer/9157481?hl=pt-BR) |
| [Business hours](#business-hours) | No published numeric limit; regular customer facing hours | [help](https://support.google.com/business/answer/3038177?hl=pt-BR) |
| [Special hours](#special-hours) | Up to 6 days in a row; each set of hours up to 24 hours | [help](https://support.google.com/business/answer/6303076?hl=pt-BR) |
| [More hours](#more-hours) | One set per service type; available types depend on the category | [help](https://support.google.com/business/answer/9876800?hl=pt-BR) |
| [Phone number](#phone-number) | 1 primary and up to 2 additional; mobile or landline, no fax | [help](https://support.google.com/business/answer/3039617?hl=pt-BR) |
| [Website](#website) | 1 URL; no published maximum length | [help](https://support.google.com/business/answer/3039617?hl=pt-BR) |
| [Booking, ordering and menu links](#booking-ordering-and-menu-links) | Up to 10 links per link category (appointment, reservation, ordering) and 1 menu or services link | [help](https://support.google.com/business/answer/6218037?hl=pt-BR) |
| [Social media links](#social-media-links) | 1 link per platform: Facebook, Instagram, LinkedIn, Pinterest, TikTok, X and YouTube | [help](https://support.google.com/business/answer/13580646?hl=pt-BR) |
| [Attributes](#attributes) | No published maximum; available attributes depend on the country and category | [help](https://support.google.com/business/answer/9049526?hl=pt-BR) |
| [Services](#services) | No limit in the Help Center; the API recommends names up to 140 characters and descriptions up to 250, and limits the structured service description to 300 | [help](https://support.google.com/business/answer/9455399?hl=pt-BR) |
| [Products](#products) | Product editor only in the US, Canada, the UK and Ireland; name, description and price limits not published in the Help Center | [help](https://support.google.com/business/answer/9124203?hl=pt-BR) |
| [Photos](#photos) | JPG or PNG, 10 KB to 5 MB, minimum 250 x 250 px, recommended 720 x 720 px | [help](https://support.google.com/business/answer/6103862?hl=pt-BR) |
| [Logo and cover photo](#logo-and-cover-photo) | Same rules as photos: JPG or PNG, 10 KB to 5 MB, minimum 250 x 250 px, recommended 720 x 720 px | [help](https://support.google.com/business/answer/6103862?hl=pt-BR) |
| [Videos](#videos) | Up to 30 seconds, up to 75 MB, 720p resolution or higher | [help](https://support.google.com/business/answer/6103862?hl=pt-BR) |
| [Posts (updates, offers and events)](#posts-updates-offers-and-events) | Character limit not published; posts older than 6 months are archived unless a date range is set; an event without times lasts 24 hours | [help](https://support.google.com/business/answer/7342169?hl=pt-BR) |
| [Questions and answers](#questions-and-answers) | The Q&A API was discontinued on 3 November 2025; the Help Center does not publish the end of the feature or a replacement | [help](https://developers.google.com/my-business/content/sunset-dates) |
| [Asking for reviews](#asking-for-reviews) | No quantity limit; the request uses the profile's official link or QR code, and the reviewer needs a Google Account | [help](https://support.google.com/contributionpolicy/answer/7400114?hl=pt-BR) |
| [Replies to reviews](#replies-to-reviews) | Character limit not published; the reply goes through policy review, usually within 10 minutes and sometimes up to 30 days | [help](https://support.google.com/business/answer/3474050?hl=pt-BR) |
| [Chat and messaging](#chat-and-messaging) | Chat and call history were removed from the profile on 31 July 2024; for eligible accounts, Google mentions contact by text message or WhatsApp | [help](https://support.google.com/business/answer/14919062?hl=en) |
| [Eligibility and profile ownership](#eligibility-and-profile-ownership) | One profile per business and location; only the owner or an authorized representative verifies and manages it | [help](https://support.google.com/business/answer/13763036?hl=pt-BR) |
| [Suspension and appeal](#suspension-and-appeal) | One appeal per suspension, through the official tool; response time not published | [help](https://support.google.com/business/answer/4569145?hl=pt-BR) |
<!-- END:matrix -->

## How to read each field

- **Limit or size.** The number Google publishes. When Google publishes
  none, the list says so instead of repeating unofficial numbers.
- **Not allowed.** What Google's guidelines and policies forbid for the
  field, including what it says may lead to removal or suspension.
- **How to fill it in.** Only with a source: a Google guideline (written
  as "Google says") or a public study with author and year (written as
  "the study found"). Fields with no sourced recommendation have none.
- **Official help.** The Help Center page, in Brazilian Portuguese where
  available. Change `hl=pt-BR` to `hl=en` or `hl=es` in the link to read
  it in another language.
- **Categories.** The full list of Business Profile categories in English,
  Portuguese and Spanish is in
  [Google-Taxonomies-EN-PT-ES](https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES).

## Fields

### Business name

<!-- BEGIN:field-nome -->
- **Limit or size:** No character limit published by Google; the rule is the real name
- **Format:** The name as used consistently on the storefront, website and stationery, and as known to customers

**Not allowed or may lead to removal or suspension**

- Unnecessary information in the name, which Google says could result in the suspension of the profile
- Marketing taglines, store codes, trademark symbols, hours, phone numbers or URLs
- Service, product or location information (for example, the neighborhood) that is not part of the real name
- All caps words that are not acronyms, special characters and legal terms (LLC, Inc.) without real world proof of use

**How to fill it in (with source)**

- Google says to put address, service area, hours and category in their own fields, not in the name (Google guideline: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))
- An individual practitioner may use a title or degree (Dr.); a sole practitioner of a brand uses the format brand: name (Google guideline: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))

Official help: [Guidelines for representing your business](https://support.google.com/business/answer/3038177?hl=pt-BR); [Edit your Business Profile](https://support.google.com/business/answer/3039617?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-nome -->

### Categories

<!-- BEGIN:field-categorias -->
- **Limit or size:** 1 primary category and up to 9 additional ones (10 in total)
- **Format:** Chosen from Google's list, with no custom categories; the first one is the primary

**Not allowed or may lead to removal or suspension**

- Using categories only as keywords or to describe attributes of the business
- Using the category of another business that operates inside yours or that contains yours
- Changing the primary category may require new verification; a significant category change is among the reasons for suspension due to change of identity

**How to fill it in (with source)**

- Google says to use as few categories as possible, the most specific one that represents the core business, and to test the phrase this business IS a, not HAS a (Google guideline: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))
- Google says not to select a category for every product or service; those go in the services and products fields (Google guideline: [Categorias do Perfil da Empresa](https://support.google.com/business/answer/7249669?hl=pt-BR))
- BrightLocal's additional categories study (2025, 1,050 locations) found an average map position of 7.6 for profiles with no additional categories and 5.9 for those using four, with variation by sector; it is a correlation, not proof of cause (Public study: [BrightLocal, additional GBP categories study, 2025](https://brightlocal.com/research/study-do-additional-gbp-categories-boost-local-rankings/))

Official help: [Business Profile categories](https://support.google.com/business/answer/7249669?hl=pt-BR); [Edit your Business Profile](https://support.google.com/business/answer/3039617?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-categorias -->

### Description

<!-- BEGIN:field-descricao -->
- **Limit or size:** 750 characters
- **Format:** Plain text, with no URL or HTML, shown as the business's own words

**Not allowed or may lead to removal or suspension**

- Links of any type
- Focus on promotions, prices and sales (the official example is Best bagels in town for $5)
- Low quality, irrelevant or distracting content, such as misspellings, gimmicky use of characters and gibberish

**How to fill it in (with source)**

- Google says to describe what the business offers, what sets it apart, how long it has been in business and its mission, focusing on the business and not on promotions (Google guideline: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))

Official help: [Edit your Business Profile](https://support.google.com/business/answer/3039617?hl=pt-BR); [Guidelines for representing your business](https://support.google.com/business/answer/3038177?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-descricao -->

### Opening date

<!-- BEGIN:field-data-de-abertura -->
- **Limit or size:** Month and year; in the past or up to 1 year in the future
- **Format:** A profile with a future date shows on Google 90 days before; after opening, it gets the recently opened label for 90 days

**Not allowed or may lead to removal or suspension**

- An incorrect date. Until opening, users cannot suggest edits or post reviews or photos

**How to fill it in (with source)**

No recommendation with a source was found for this field, so none is given.

Official help: [Opening date](https://support.google.com/business/answer/9174409?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-data-de-abertura -->

### Address

<!-- BEGIN:field-endereco -->
- **Limit or size:** Up to 5 address lines (API); no published character limit
- **Format:** Full official street address, with building, suite and floor; with no street number, set the pin on the map

**Not allowed or may lead to removal or suspension**

- P.O. boxes or mailboxes at remote locations (a profile with a P.O. box is suspended)
- Virtual offices with no operation on site; coworking only with own signage, customer service and staff during stated hours
- URLs or keywords in the address lines
- Moving by renaming the profile when the business identity is tied to the location: the right way is to mark the profile as closed and create another

**How to fill it in (with source)**

- Google says to use a precise, accurate address with only what is part of the official address, and to mention cross streets or landmarks only where the official address does not locate the business (Google guideline: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))

Official help: [Edit your address](https://support.google.com/business/answer/2853879?hl=pt-BR); [Business Profile policies overview](https://support.google.com/business/answer/13762416?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-endereco -->

### Service area

<!-- BEGIN:field-area-de-atendimento -->
- **Limit or size:** Up to 20 areas; overall boundary of about 2 hours of driving from the base; no radius
- **Format:** Cities, postal codes or other areas; an approved edit takes up to 48 hours

**Not allowed or may lead to removal or suspension**

- A radius around the business (older radius areas cannot be edited)
- Showing the address when the business does not serve customers there
- Age restricted businesses (alcohol, cannabis, weapons) as service area only, with no storefront

**How to fill it in (with source)**

- Google says to hide the address when the business goes to the customer and does not serve them on site, and to be as specific and accurate as possible with the areas (Google guideline: [Gerenciar a área de cobertura](https://support.google.com/business/answer/9157481?hl=pt-BR))

Official help: [Manage your service area](https://support.google.com/business/answer/9157481?hl=pt-BR); [Guidelines for representing your business](https://support.google.com/business/answer/3038177?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-area-de-atendimento -->

### Business hours

<!-- BEGIN:field-horario -->
- **Limit or size:** No published numeric limit; regular customer facing hours
- **Format:** Hours when the business serves customers; the current seasonal hours may be used as regular hours

**Not allowed or may lead to removal or suspension**

- Setting hours for a business whose hours vary by activity or that serves by appointment only (hotels, schools, cinemas, event venues, among the official examples)
- Hours in the business name

**How to fill it in (with source)**

- Google gives rules by sector: a bank lists lobby hours, a gas station pump hours and a restaurant dine-in hours, and departments have hours on their own profile (Google guideline: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))

Official help: [Guidelines for representing your business](https://support.google.com/business/answer/3038177?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-horario -->

### Special hours

<!-- BEGIN:field-horario-especial -->
- **Limit or size:** Up to 6 days in a row; each set of hours up to 24 hours
- **Format:** For holidays, events and short closures; shows only when the profile is open with main hours

**Not allowed or may lead to removal or suspension**

- Using special hours for a closure of 7 days or more, or of uncertain length: in that case, mark the profile as temporarily closed

**How to fill it in (with source)**

- Google says to confirm hours for official holidays, even when they are the same as regular hours (Google guideline: [Definir horário especial](https://support.google.com/business/answer/6303076?hl=pt-BR))

Official help: [Set special hours](https://support.google.com/business/answer/6303076?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-horario-especial -->

### More hours

<!-- BEGIN:field-mais-horarios -->
- **Limit or size:** One set per service type; available types depend on the category
- **Format:** Hours for specific services (delivery, pickup, drive-through, happy hour); shows only after regular hours are set

**Not allowed or may lead to removal or suspension**

- No specific prohibition is published; the general guidelines on accurate information apply

**How to fill it in (with source)**

- Google says that, generally, more hours should be a subset of the primary hours (Google guideline: [Mais horários](https://support.google.com/business/answer/9876800?hl=pt-BR))

Official help: [More hours](https://support.google.com/business/answer/9876800?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-mais-horarios -->

### Phone number

<!-- BEGIN:field-telefone -->
- **Limit or size:** 1 primary and up to 2 additional; mobile or landline, no fax
- **Format:** A number under the direct control of the business that connects to the location as directly as possible

**Not allowed or may lead to removal or suspension**

- A number that redirects or refers to one that is not the business's, including social media pages
- Premium rate numbers, regardless of the rate charged
- Phone number in the business name

**How to fill it in (with source)**

- Google says to use a local phone number instead of a central call center helpline whenever possible (Google guideline: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))

Official help: [Edit your Business Profile](https://support.google.com/business/answer/3039617?hl=pt-BR); [Guidelines for representing your business](https://support.google.com/business/answer/3038177?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-telefone -->

### Website

<!-- BEGIN:field-site -->
- **Limit or size:** 1 URL; no published maximum length
- **Format:** Full URL, including http:// or https://

**Not allowed or may lead to removal or suspension**

- A URL that redirects or refers to a page that is not the business's, including social media pages
- A website whose content is not owned and managed by the business

**How to fill it in (with source)**

- Google's documentation says to use the URL that represents that individual location, not a generic site for the brand or all locations (Google guideline: [Business Information API, accounts.locations](https://developers.google.com/my-business/reference/businessinformation/rest/v1/accounts.locations))
- Google says to make sure that Googlebot is not blocked on the site (Google guideline: [Editar o Perfil da Empresa](https://support.google.com/business/answer/3039617?hl=pt-BR))

Official help: [Edit your Business Profile](https://support.google.com/business/answer/3039617?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-site -->

### Booking, ordering and menu links

<!-- BEGIN:field-links-de-acao -->
- **Limit or size:** Up to 10 links per link category (appointment, reservation, ordering) and 1 menu or services link
- **Format:** One link can be marked as the business's preferred; third party links may appear on their own and can be hidden

**Not allowed or may lead to removal or suspension**

- Menu links that go directly to third party ordering or delivery services
- Sample menus with only popular items

**How to fill it in (with source)**

No recommendation with a source was found for this field, so none is given.

Official help: [Local business links](https://support.google.com/business/answer/6218037?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-links-de-acao -->

### Social media links

<!-- BEGIN:field-redes-sociais -->
- **Limit or size:** 1 link per platform: Facebook, Instagram, LinkedIn, Pinterest, TikTok, X and YouTube
- **Format:** Feature available only in some regions

**Not allowed or may lead to removal or suspension**

- A social media profile that is not the business's

**How to fill it in (with source)**

No recommendation with a source was found for this field, so none is given.

Official help: [Add social media links](https://support.google.com/business/answer/13580646?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-redes-sociais -->

### Attributes

<!-- BEGIN:field-atributos -->
- **Limit or size:** No published maximum; available attributes depend on the country and category
- **Format:** Factual ones (accessibility, outdoor seating) the business edits; subjective ones come from customer input; identity ones the business opts in or out of

**Not allowed or may lead to removal or suspension**

- Marking an attribute that is not true at the location; a franchise cannot declare itself a small business

**How to fill it in (with source)**

- Google gives accessibility criteria: an entrance at least 1 meter (3 feet) wide with no steps (or with a ramp), and not marking yes if there are only revolving doors (Google guideline: [Atributos do Perfil da Empresa](https://support.google.com/business/answer/9049526?hl=pt-BR))

Official help: [Business Profile attributes](https://support.google.com/business/answer/9049526?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-atributos -->

### Services

<!-- BEGIN:field-servicos -->
- **Limit or size:** No limit in the Help Center; the API recommends names up to 140 characters and descriptions up to 250, and limits the structured service description to 300
- **Format:** Services suggested by category or custom ones, which can be grouped, with optional price and description; available for some categories

**Not allowed or may lead to removal or suspension**

- Profanity, gibberish, personal information, prices or phone numbers in custom service names (services that violate the policy are rejected automatically)

**How to fill it in (with source)**

- Google says to pick the services suggested for the category first and create a custom one only when the service is not listed; the price goes in the price field, never in the name (Google guideline: [Adicionar ou editar serviços](https://support.google.com/business/answer/9455399?hl=pt-BR))

Official help: [Add or edit services](https://support.google.com/business/answer/9455399?hl=pt-BR); [Business Information API (ServiceItem)](https://developers.google.com/my-business/reference/businessinformation/rest/v1/accounts.locations). Checked on: 2026-12-18.
<!-- END:field-servicos -->

### Products

<!-- BEGIN:field-produtos -->
- **Limit or size:** Product editor only in the US, Canada, the UK and Ireland; name, description and price limits not published in the Help Center
- **Format:** A form with fields and product images, or the Local Inventory app connected to the point of sale

**Not allowed or may lead to removal or suspension**

- Products and services regulated by the Shopping ads policy, such as alcohol, tobacco, gambling, financial services, pharmaceuticals, unapproved supplements and medical devices
- Submitting a product that violates the policy may result in removal of the entire catalog, including compliant products

**How to fill it in (with source)**

No recommendation with a source was found for this field, so none is given.

Official help: [Product editor](https://support.google.com/business/answer/9124203?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-produtos -->

### Photos

<!-- BEGIN:field-fotos -->
- **Limit or size:** JPG or PNG, 10 KB to 5 MB, minimum 250 x 250 px, recommended 720 x 720 px
- **Format:** Shown after the profile is verified, usually within 24 to 48 hours; status pending, not approved or live

**Not allowed or may lead to removal or suspension**

- Low quality media, which may be removed with no right to appeal
- Screenshots, stock photos, GIFs, collages, heavily edited or manipulated photos, images created by others, borders or pasted text
- Content prohibited by the Google Maps contribution policy

**How to fill it in (with source)**

- Google says to use real photos of the location itself, sharp, well lit and without excessive filters, that represent reality (Google guideline: [Adicionar ou remover fotos e vídeos](https://support.google.com/business/answer/6103862?hl=pt-BR))
- Google's photo tips page suggests at least three good photos of each type, such as exterior, interior, products, team and work in progress (Google guideline: [Dicas de fotos para o Perfil da Empresa](https://support.google.com/business/answer/6123536?hl=en))

Official help: [Add or remove photos and videos](https://support.google.com/business/answer/6103862?hl=pt-BR); [Photo and video quality requirements](https://support.google.com/contributionpolicy/answer/7411351?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-fotos -->

### Logo and cover photo

<!-- BEGIN:field-logotipo-e-capa -->
- **Limit or size:** Same rules as photos: JPG or PNG, 10 KB to 5 MB, minimum 250 x 250 px, recommended 720 x 720 px
- **Format:** The logo shows only with name, valid street address, categories, phone and hours filled in; the chosen cover is not guaranteed to be the first image

**Not allowed or may lead to removal or suspension**

- No specific prohibition published; the photo quality rules apply, and a low quality cover may be replaced by a user submitted photo

**How to fill it in (with source)**

No recommendation with a source was found for this field, so none is given.

Official help: [Add or remove photos and videos](https://support.google.com/business/answer/6103862?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-logotipo-e-capa -->

### Videos

<!-- BEGIN:field-videos -->
- **Limit or size:** Up to 30 seconds, up to 75 MB, 720p resolution or higher
- **Format:** Accepted file format not published in the Help Center

**Not allowed or may lead to removal or suspension**

- Shaky, out of focus or corrupted videos, and anything that violates the content policy

**How to fill it in (with source)**

No recommendation with a source was found for this field, so none is given.

Official help: [Add or remove photos and videos](https://support.google.com/business/answer/6103862?hl=pt-BR); [Photo and video quality requirements](https://support.google.com/contributionpolicy/answer/7411351?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-videos -->

### Posts (updates, offers and events)

<!-- BEGIN:field-posts -->
- **Limit or size:** Character limit not published; posts older than 6 months are archived unless a date range is set; an event without times lasts 24 hours
- **Format:** Update with text, photo, video and button; an offer requires a title, dates and times; an event requires a title, dates and start and end times; posts can be scheduled and repeated

**Not allowed or may lead to removal or suspension**

- Phone numbers, emails or social handles in the text that cannot be tied to the business (the post may be rejected)
- Content about products of regulated sectors (alcohol, tobacco, pharmaceuticals, medical devices, gambling, weapons, financial services and others), even when the business may post
- Hotels cannot create offer posts or mention promotions or discounts
- Links to malware, phishing or pornography, sexual content and offensive language

**How to fill it in (with source)**

- Google says to use the Call now button, which uses the verified phone number, instead of writing the number in the text (Google guideline: [Políticas de conteúdo do Perfil da Empresa](https://support.google.com/business/answer/10693375?hl=pt-BR))
- Google says to use a descriptive title, complete dates, professional text without characters that add no value, and a button that leads to a site where the action can be completed (Google guideline: [Criar posts no Perfil da Empresa](https://support.google.com/business/answer/7342169?hl=pt-BR))

Official help: [Create posts on your Business Profile](https://support.google.com/business/answer/7342169?hl=pt-BR); [Business Profile content policies](https://support.google.com/business/answer/10693375?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-posts -->

### Questions and answers

<!-- BEGIN:field-perguntas-e-respostas -->
- **Limit or size:** The Q&A API was discontinued on 3 November 2025; the Help Center does not publish the end of the feature or a replacement
- **Format:** Google said it was updating the Q&A functionality and user experience; questions and answers can no longer be read or posted through the API

**Not allowed or may lead to removal or suspension**

- The Google Maps contribution policy applied; no new rule published

**How to fill it in (with source)**

No recommendation with a source was found for this field, so none is given.

Official help: [Business Profile APIs sunset dates](https://developers.google.com/my-business/content/sunset-dates); [Q&A API change log](https://developers.google.com/my-business/content/qanda/change-log). Checked on: 2026-12-18.
<!-- END:field-perguntas-e-respostas -->

### Asking for reviews

<!-- BEGIN:field-avaliacoes -->
- **Limit or size:** No quantity limit; the request uses the profile's official link or QR code, and the reviewer needs a Google Account
- **Format:** Link or QR code generated in the Business Profile (the QR code only in a desktop browser), to send by email, WhatsApp, social media, receipt or display in the store

**Not allowed or may lead to removal or suspension**

- Offering incentives (payment, discounts, free goods or services) in exchange for a review or for removing a negative review
- Discouraging negative reviews or asking only satisfied customers for reviews
- Requiring or pressuring reviews on site, asking for specific content or giving staff a target number of reviews
- Reviews with a conflict of interest (employee, former employee, relative, competitor) or posted from several accounts
- Sanctions include blocking new reviews for a period, unpublishing reviews and showing a public notice that fake reviews were removed

**How to fill it in (with source)**

- Google allows asking for and encouraging reviews that reflect a genuine experience, without offering anything in return, and notes that a mix of positive and negative reviews looks more trustworthy (Google guideline: [Dicas para receber e responder avaliações](https://support.google.com/business/answer/3474122?hl=pt-BR))
- BrightLocal's consumer survey (2026, 1,002 US adults, self reported) found that 74% look for reviews written in the last three months (Public study: [BrightLocal, Local Consumer Review Survey 2026](https://www.brightlocal.com/research/local-consumer-review-survey/))

Official help: [Prohibited and restricted content (Google Maps)](https://support.google.com/contributionpolicy/answer/7400114?hl=pt-BR); [Ask for reviews with a link or QR code](https://support.google.com/business/answer/16816815?hl=pt-BR); [Restrictions for fake engagement](https://support.google.com/business/answer/14114287?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-avaliacoes -->

### Replies to reviews

<!-- BEGIN:field-respostas-a-avaliacoes -->
- **Limit or size:** Character limit not published; the reply goes through policy review, usually within 10 minutes and sometimes up to 30 days
- **Format:** Public reply, in the business's name, only with a verified profile; the reviewer is notified and may change the review; the reply can be edited

**Not allowed or may lead to removal or suspension**

- Exposing the customer's private data or attacking the reviewer; the content policies apply

**How to fill it in (with source)**

- Google says to keep replies short, simple and personal, with no sales tone or offers, timely, and, for negative reviews, to own the mistake and take the conversation to direct contact (Google guideline: [Dicas para receber e responder avaliações](https://support.google.com/business/answer/3474122?hl=pt-BR))
- BrightLocal's consumer survey (2026, 1,002 US adults, self reported) found that 89% expect business owners to respond to reviews (Public study: [BrightLocal, Local Consumer Review Survey 2026](https://www.brightlocal.com/research/local-consumer-review-survey/))
- A Marketing Science study (2017) of hotels on TripAdvisor found that after they started replying they received on average about 0.12 more stars and 12% more reviews; it is not Google data (Public study: [Marketing Science, vol. 36, n. 5, 2017](https://pubsonline.informs.org/doi/10.1287/mksc.2017.1043))

Official help: [Read and reply to reviews](https://support.google.com/business/answer/3474050?hl=pt-BR); [Tips to get and reply to reviews](https://support.google.com/business/answer/3474122?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-respostas-a-avaliacoes -->

### Chat and messaging

<!-- BEGIN:field-mensagens -->
- **Limit or size:** Chat and call history were removed from the profile on 31 July 2024; for eligible accounts, Google mentions contact by text message or WhatsApp
- **Format:** New conversations were blocked on 15 July 2024; quote requests through chat were also removed

**Not allowed or may lead to removal or suspension**

- No rule in force, because the feature was removed

**How to fill it in (with source)**

No recommendation with a source was found for this field, so none is given.

Official help: [Chat and call history discontinued](https://support.google.com/business/answer/14919062?hl=en). Checked on: 2026-12-18.
<!-- END:field-mensagens -->

### Eligibility and profile ownership

<!-- BEGIN:field-elegibilidade-e-representacao -->
- **Limit or size:** One profile per business and location; only the owner or an authorized representative verifies and manages it
- **Format:** The business must make in person contact with customers during stated hours, at the address or by going to them

**Not allowed or may lead to removal or suspension**

- Not eligible: rental or for sale properties, online only businesses, lead generation agents, brands or organizations without a location, classes or meetings at a venue they do not represent
- A representative (including an SEO agency) that claims the profile without the owner's express consent, makes false claims or does not transfer ownership when the owner asks: may result in suspension of the profile and the account
- Suspension reasons Google lists: an account not in good standing, a pattern of violations, a business that does not exist at the location, P.O. boxes, change of identity and moving without a new profile

**How to fill it in (with source)**

- Google tells representatives to keep the owner informed, use the business's official phone and website and transfer ownership as soon as the owner asks (Google guideline: [Qualificação e propriedade do Perfil da Empresa](https://support.google.com/business/answer/13763036?hl=pt-BR))

Official help: [Business Profile eligibility and ownership](https://support.google.com/business/answer/13763036?hl=pt-BR); [Business Profile policies overview](https://support.google.com/business/answer/13762416?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-elegibilidade-e-representacao -->

### Suspension and appeal

<!-- BEGIN:field-suspensao-e-contestacao -->
- **Limit or size:** One appeal per suspension, through the official tool; response time not published
- **Format:** Evidence with the same name and address as the profile: official registration, business license, tax certificate or utility bill; a restricted Google Account is appealed first

**Not allowed or may lead to removal or suspension**

- Creating a new profile for the same business while the original is suspended

**How to fill it in (with source)**

- Google says to fix what violated the guidelines and submit the appeal once, with documents that prove the profile's name and address (Google guideline: [Perfis suspensos e contestação](https://support.google.com/business/answer/4569145?hl=pt-BR))

Official help: [Suspended profiles and appeals](https://support.google.com/business/answer/4569145?hl=pt-BR). Checked on: 2026-12-18.
<!-- END:field-suspensao-e-contestacao -->

## Evaluated and left out

Limits, features and sources that were researched but did not make the list, with the reason.

<!-- BEGIN:excluded -->
| Field or source | Why it is not in the list |
|---|---|
| Limite de caracteres do nome | Google does not publish a limit in the Help Center or the API. The number that circulates comes from a community forum, which is not an official source. |
| Limite de caracteres de posts e de respostas a avaliações | It does not appear in the Help Center or the API reference. The numbers cited in third party guides were not confirmed in an official source. |
| Limites de produtos (nome, descrição, preço, foto) | The product editor page does not state limits, and the feature is not available in Brazil. Merchant Center limits belong to another product. |
| Substituto das perguntas e respostas | The link between the end of Q&A and the Gemini question feature in Maps comes from the press and third parties. Google's official announcement does not make that link. |
| Mensagens por SMS ou WhatsApp | Mentioned on the chat discontinuation page for eligible accounts, but the eligibility conditions were not opened in an official source. |
| Pesquisa de fatores de ranqueamento local de 2026 | It is expert opinion, not measurement, and it is run by a company that sells local SEO services. The list only uses Google guidelines or public studies by platforms or journals. |
| Estudos de ferramentas citados só em resultado de busca | Studies on review counts, reply rates and profile volume appeared in search results, but the original page was not opened and checked. |
| Limite de horários por dia, de serviços e de atributos | No official page read gives a maximum number. |
<!-- END:excluded -->

## FAQ

**Does filling in every field improve rankings?**
This list does not say so. Google states that the categories selected
affect local ranking, and the studies cited show correlations, not
causes. No field is a guarantee of position.

**Do Questions and answers still exist?**
Google discontinued the Q&A API on 3 November 2025 and said it was
updating the feature. The Help Center does not publish an end date or a
replacement for the feature itself.

**Can I ask customers for reviews?**
Yes, everyone, with the official link or QR code, without incentives and
without asking only satisfied customers. Regulated professions in Brazil
also follow their council's rules, collected in
[publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas).

**Can I use this list with my clients?**
Yes, commercially too, as long as you credit the source (CC BY 4.0).

## Limitations

- Google changes limits, features and policies without notice. Each
  field has the date it was checked.
- Some limits are not published by Google (name, posts, replies,
  products). The list leaves them blank instead of repeating unofficial
  numbers.
- Brazilian Portuguese Help Center pages carry a notice that they may
  contain machine translated content. Numbers were checked against the
  English version.
- Recommendations from studies are correlations or opinion surveys, as
  each one says. None of them is a promise of position or results.
- Features vary by country and category (products, social links, some
  attributes and links).

## Method

1. Each field was read in the Google Help Center, in Brazilian
   Portuguese and English, and in the Business Profile API reference when
   the Help Center was silent. Community forums and blogs were used only
   to find the official page, never as the source of a limit.
2. Recommendations entered only with a source: a Google guideline or a
   public study by a platform or journal, with year and sample, checked on
   the original page. Studies by SEO agencies or consultants were not
   used.
3. Anything that could not be confirmed is in
   [Evaluated and left out](#evaluated-and-left-out).

Last check: 2026-12-18.

## File formats

| File | What it holds |
|---|---|
| [`data/campos.json`](data/campos.json) | Single source of the list: fields, limits, prohibitions, recommendations with sources, help links and what was left out, in Portuguese, English and Spanish |
| [`data/campos.csv`](data/campos.csv) | One row per field, generated from the JSON, for spreadsheets |
| [`data/recomendacoes.csv`](data/recomendacoes.csv) | One row per recommendation, with source type, source and link |
| [`scripts/build.py`](scripts/build.py) | Validates the JSON and generates the CSVs and the tables of the three READMEs. Python standard library only |

To change the list, edit the JSON and run:

```
python scripts/build.py
```

GitHub Actions runs `python scripts/build.py --check` on every push and
pull request, and fails if the CSVs or the READMEs are out of date.

## Related repositories

Other open source repositories by the same author:

- [Google-Taxonomies-EN-PT-ES](https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES): Google Business Profile categories in English, Portuguese and Spanish, with the same ids, to choose the primary and additional categories.
- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): Brazilian business directories for local SEO and NAP citations, to keep name, address and phone consistent outside Google.
- [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas): Advertising rules of Brazilian professional councils for the profile, reviews and posts of regulated professions.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): JSON-LD templates for Brazilian local businesses, to match the website data with the profile.

## Contributing

Corrections, limits Google changed and new official pages are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for the criteria and the format.

## Author

[Lucas Ferraz](https://lucasferraz.com) is an SEO, website development and Generative Engine Optimization specialist and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## License

The list content (tables, notes, CSV and JSON) is licensed under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/),
see [LICENSE](LICENSE). The script is under the MIT license, see
[LICENSE-CODE](LICENSE-CODE). Google, Google Business Profile and Google
Maps are trademarks of Google LLC; this list is independent and not
endorsed by Google.
