<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MerabSamkharadze/MerabSamkharadze/main/assets/hero-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/MerabSamkharadze/MerabSamkharadze/main/assets/hero-light.svg">
    <img alt="Merab Samkharadze — Web Developer, Tbilisi, Georgia" src="https://raw.githubusercontent.com/MerabSamkharadze/MerabSamkharadze/main/assets/hero-dark.svg">
  </picture>
</p>

<p align="center">
  <a href="https://merab-samkharadze-portfolio.vercel.app/"><img alt="Portfolio" src="https://raw.githubusercontent.com/MerabSamkharadze/MerabSamkharadze/main/assets/btn-portfolio.svg"></a>
  <a href="https://www.linkedin.com/in/merab-samkharadze-15301b131"><img alt="LinkedIn" src="https://raw.githubusercontent.com/MerabSamkharadze/MerabSamkharadze/main/assets/btn-linkedin.svg"></a>
  <a href="mailto:samkharadzemerab@gmail.com"><img alt="Email" src="https://raw.githubusercontent.com/MerabSamkharadze/MerabSamkharadze/main/assets/btn-email.svg"></a>
  <a href="https://merab-samkharadze-portfolio.vercel.app/Merab_Samkharadze_CV.pdf"><img alt="Download CV" src="https://raw.githubusercontent.com/MerabSamkharadze/MerabSamkharadze/main/assets/btn-cv.svg"></a>
</p>

## whoami

I build the whole page and what stands behind it: Angular and Next.js on the front, Nest.js and
Python on the back, and the PostgreSQL both of them talk to. All of it ships on the date marketing
picked — because that date does not move.

Right now that means **two production Angular products at the same time**: a promotions platform
with **100k+ active users**, and a cross-border HealthTech marketplace where I joined a codebase
somebody else had been writing for three and a half months and have since written **about 80%**
of it. On my own time I built and shipped a bilingual job board end to end — PostgreSQL schema,
row-level security, the crawlers that keep the feed full, and the SEO layer. All 303 commits are
mine.

I came to this from economics — BSc and MSc from Tbilisi State University — which is probably why
I measure before I optimise. It is how I found and deleted **7 seconds** of pointless work from a
page load, and how I proved a WebSocket failure was a server-side specification violation rather
than a client bug.

## Shipping right now

<table>
<tr>
<td width="33%" valign="top">

**Crocobet**<br>
<sub>Angular Developer · 07/2025 → now</sub>

Promotions and campaigns platform — leaderboards, prize wheels, quests, raffles. Real-time
campaign state in NgRx, a shared library every campaign is assembled from, and a launch calendar
that treats the date as a fact.

`100k+` active users<br>
`20+` campaign UIs shipped<br>
`50+` shared components<br>
`5` heaviest modules made lazy + OnPush

</td>
<td width="33%" valign="top">

**MedSocial**<br>
<sub>Angular Developer, remote · 06/2026 → now</sub>

Cross-border HealthTech marketplace. I joined an Angular 21 codebase three and a half months in,
audited it into a prioritised backlog, and built the whole doctor–patient chat over WebSockets:
presence, typing, optimistic send, an offline outbox and gap healing over REST.

`~80%` of the source is mine<br>
`9.4s → 0ms` listings page<br>
`33 → 0` failing spec files<br>
`86 → 540` tests

</td>
<td width="33%" valign="top">

**dasaqmdi.com**<br>
<sub>My own product · live</sub>

Bilingual job board serving seekers, employers and admins from one codebase. Idempotent crawlers
parse Georgian ad text from external sources into structured fields; search is built for how this
market actually types, Georgian words in Latin letters, expanded through transliteration before
the index.

`303` commits, all mine<br>
`53` row-level security policies<br>
`37` migrations across 14 tables<br>
`tsvector + GIN` full-text search

</td>
</tr>
</table>

<sub>Before that: React and Next.js at **Adaptcore** (09/2024 – 04/2025) — front end from an empty
repository to a live product three businesses run their day on. 25% faster loads, 15% fewer
post-release bugs after I made code review mandatory.</sub>

## Stack

<table width="100%">
<tr><td width="170"><b>Front end</b></td><td><img alt="Angular 14—21" src="https://img.shields.io/badge/Angular_14—21-0D0F11?style=flat-square&logo=angular&logoColor=DD0031"> <img alt="Next.js" src="https://img.shields.io/badge/Next.js-0D0F11?style=flat-square&logo=nextdotjs&logoColor=FFFFFF"> <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-0D0F11?style=flat-square&logo=typescript&logoColor=3178C6"> <img alt="RxJS" src="https://img.shields.io/badge/RxJS-0D0F11?style=flat-square&logo=reactivex&logoColor=B7178C"> <img alt="NgRx" src="https://img.shields.io/badge/NgRx-0D0F11?style=flat-square&logo=ngrx&logoColor=BA2BD2"> <img alt="React" src="https://img.shields.io/badge/React-0D0F11?style=flat-square&logo=react&logoColor=61DAFB"> <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-0D0F11?style=flat-square&logo=javascript&logoColor=F7DF1E"></td></tr>
<tr><td width="170"><b>Back end</b></td><td><img alt="Python" src="https://img.shields.io/badge/Python-0D0F11?style=flat-square&logo=python&logoColor=3776AB"> <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-0D0F11?style=flat-square&logo=fastapi&logoColor=009688"> <img alt="NestJS" src="https://img.shields.io/badge/NestJS-0D0F11?style=flat-square&logo=nestjs&logoColor=E0234E"> <img alt="Node.js" src="https://img.shields.io/badge/Node.js-0D0F11?style=flat-square&logo=nodedotjs&logoColor=5FA04E"> <img alt="WebSockets" src="https://img.shields.io/badge/WebSockets-0D0F11?style=flat-square&logo=socketdotio&logoColor=FFFFFF"> <img alt="JWT / RBAC" src="https://img.shields.io/badge/JWT_/_RBAC-0D0F11?style=flat-square&logo=jsonwebtokens&logoColor=D63AFF"></td></tr>
<tr><td width="170"><b>Data</b></td><td><img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-0D0F11?style=flat-square&logo=postgresql&logoColor=4169E1"> <img alt="Prisma" src="https://img.shields.io/badge/Prisma-0D0F11?style=flat-square&logo=prisma&logoColor=FFFFFF"> <img alt="Supabase" src="https://img.shields.io/badge/Supabase-0D0F11?style=flat-square&logo=supabase&logoColor=3FCF8E"> <img alt="MySQL" src="https://img.shields.io/badge/MySQL-0D0F11?style=flat-square&logo=mysql&logoColor=4479A1"> <img alt="Neon" src="https://img.shields.io/badge/Neon-0D0F11?style=flat-square&logo=neon&logoColor=00E599"></td></tr>
<tr><td width="170"><b>Styling & markup</b></td><td><img alt="SCSS / BEM" src="https://img.shields.io/badge/SCSS_/_BEM-0D0F11?style=flat-square&logo=sass&logoColor=CC6699"> <img alt="Tailwind" src="https://img.shields.io/badge/Tailwind-0D0F11?style=flat-square&logo=tailwindcss&logoColor=06B6D4"> <img alt="CSS" src="https://img.shields.io/badge/CSS-0D0F11?style=flat-square&logo=css&logoColor=663399"> <img alt="HTML5" src="https://img.shields.io/badge/HTML5-0D0F11?style=flat-square&logo=html5&logoColor=E34F26"> <img alt="PrimeNG" src="https://img.shields.io/badge/PrimeNG-0D0F11?style=flat-square&logo=primeng&logoColor=DD0031"></td></tr>
<tr><td width="170"><b>Testing</b></td><td><img alt="Vitest" src="https://img.shields.io/badge/Vitest-0D0F11?style=flat-square&logo=vitest&logoColor=6E9F18"> <img alt="Jest" src="https://img.shields.io/badge/Jest-0D0F11?style=flat-square&logo=jest&logoColor=C21325"> <img alt="Jasmine / Karma" src="https://img.shields.io/badge/Jasmine_/_Karma-0D0F11?style=flat-square&logo=jasmine&logoColor=8A4182"> <img alt="Zod" src="https://img.shields.io/badge/Zod-0D0F11?style=flat-square&logo=zod&logoColor=3E67B1"></td></tr>
<tr><td width="170"><b>3D & canvas</b></td><td><img alt="three.js" src="https://img.shields.io/badge/three.js-0D0F11?style=flat-square&logo=threedotjs&logoColor=FFFFFF"> <img alt="React Three Fiber" src="https://img.shields.io/badge/React_Three_Fiber-0D0F11?style=flat-square&logo=react&logoColor=61DAFB"> <img alt="WebGL" src="https://img.shields.io/badge/WebGL-0D0F11?style=flat-square&logo=webgl&logoColor=E34F26"></td></tr>
<tr><td width="170"><b>Tooling</b></td><td><img alt="Git" src="https://img.shields.io/badge/Git-0D0F11?style=flat-square&logo=git&logoColor=F05032"> <img alt="Docker" src="https://img.shields.io/badge/Docker-0D0F11?style=flat-square&logo=docker&logoColor=2496ED"> <img alt="Nx" src="https://img.shields.io/badge/Nx-0D0F11?style=flat-square&logo=nx&logoColor=4FA8FF"> <img alt="Vite" src="https://img.shields.io/badge/Vite-0D0F11?style=flat-square&logo=vite&logoColor=646CFF"> <img alt="Vercel" src="https://img.shields.io/badge/Vercel-0D0F11?style=flat-square&logo=vercel&logoColor=FFFFFF"> <img alt="Firebase" src="https://img.shields.io/badge/Firebase-0D0F11?style=flat-square&logo=firebase&logoColor=FFCA28"> <img alt="Figma / Zeplin" src="https://img.shields.io/badge/Figma_/_Zeplin-0D0F11?style=flat-square&logo=figma&logoColor=F24E1E"> <img alt="Jira" src="https://img.shields.io/badge/Jira-0D0F11?style=flat-square&logo=jira&logoColor=0052CC"> <img alt="Postman" src="https://img.shields.io/badge/Postman-0D0F11?style=flat-square&logo=postman&logoColor=FF6C37"></td></tr>
</table>

## Working with AI

I build with Claude Code and Cursor in the loop — **ekho**, **dasaqmdi** and the parking simulator
each carry the instruction file that drives it — and nothing reaches a main branch because a model
said it was right.

The rule I work by is the one ekho enforces in code: a language model only ever verifies cheap,
high-recall candidates, and its answer is thrown away unless the quote it cites appears in the
transcript verbatim. Output that cannot be checked is not a result. In practice that means reading
generated code before running it, keeping `mypy --strict`, a linter and tests between a model and
the branch, and reviewing an AI-written migration or crawler exactly the way I review anyone else's.

## Built because I wanted it to exist

| Project | What it is |
|---|---|
| [**jobs-ge-crawler**](https://github.com/MerabSamkharadze/jobs-ge-crawler) | A polite, restartable crawler that turns jobs.ge ads into rows you can query: rate limiting that honours Retry-After, idempotent upserts so an interrupted run just runs again, and raw pages kept so a parser fix replays offline. Georgian pay lines and city names are the hard part, and the reason it has 44 tests.<br><sub>Python · SQLite · requests · pytest</sub> |
| [**ekho**](https://github.com/MerabSamkharadze/ekho) | Finds who and what is mentioned in Georgian-language audio — speech recognition with timestamps, Georgian morphology, and an LLM whose quote must appear in the transcript verbatim or the answer is thrown away. Early days: the toolchain, migrations and cross-platform CI are in, and the pipeline lands a stage at a time — each one keeping its state in Postgres so it can be retried.<br><sub>Python 3.12 · PostgreSQL · Docker · uv</sub> |
| [**Kvali**](https://github.com/MerabSamkharadze/chatwith) | Written conversations with reconstructions of people from history, built only from what they actually wrote — which first meant collecting it. A restartable scraper pulled 253 documents, 7.6 MB of Georgian, from Wikisource, the MediaWiki API and the National Library's digital archive, keeping the author's text and dropping the editors' notes. The model's quotations are then checked against that corpus word for word. The first voice is Ilia Chavchavadze.<br><sub>Node.js · TypeScript · MediaWiki API · Claude API</sub> |
| [**b2b-crm-api**](https://github.com/MerabSamkharadze/b2b-crm-api) | CRM API built the way I argue backends should be: encapsulated services, interface-driven providers, DTO validation on every request contract, JWT with role guards.<br><sub>NestJS · Prisma · PostgreSQL</sub> |
| [**AVP Simulator**](https://github.com/MerabSamkharadze/Parking-Model)<br><sub>[live ↗](https://parkingmodel-lac.vercel.app)</sub> | Interactive 3D model of an automated underground car park: a deterministic simulation engine, and a three.js scene that only ever visualises engine state.<br><sub>Next.js · three.js · R3F · zustand</sub> |
| [**ჩერია · cheria**](https://github.com/MerabSamkharadze/cheria)<br><sub>[live ↗](https://cheria.ge)</sub> | Catalogue e-commerce for a Georgian handmade-crochet brand that until now sold only through Instagram DMs. Georgian-first, self-hosted Georgian fonts.<br><sub>Next.js · Neon Postgres · Tailwind</sub> |
| [**flow**](https://github.com/MerabSamkharadze/flow)<br><sub>[live ↗](https://flow-wheat-omega.vercel.app)</sub> | Angular workspace built around NgRx — store, effects and entity adapters wired to Firebase, the pattern I use at work taken apart and rebuilt.<br><sub>Angular · NgRx · Firebase</sub> |
| [**portfolio**](https://github.com/MerabSamkharadze/portfolio)<br><sub>[live ↗](https://merab-samkharadze-portfolio.vercel.app)</sub> | Angular 21: standalone components, signal state, zoneless change detection, 47 unit tests, and ESLint rules that fail the build when an import crosses an architectural boundary.<br><sub>Angular · Tailwind · Vitest</sub> |

## On GitHub

<sub>Most of my production work lives in private and company repositories, so what follows counts
only the public side — side projects, experiments and the things I build in the evenings.</sub>

<p align="center">
  <img alt="Contribution streak" height="165" src="https://streak-stats.demolab.com?user=MerabSamkharadze&hide_border=true&background=0D0F11&ring=FF5D2A&fire=FF9D47&currStreakLabel=FF5D2A&sideLabels=C9CDD4&dates=7E8695&stroke=292C32&sideNums=C9CDD4&currStreakNum=FF5D2A&excludeDaysLabel=7E8695&card_width=420">
  <img alt="Most used languages" height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=MerabSamkharadze&layout=compact&hide_border=true&bg_color=0D0F11&title_color=FF5D2A&text_color=C9CDD4&langs_count=6&exclude_repo=chatwith,fullstack-hy2020.github.io&card_width=330">
</p>

## Say hello

I am open to new opportunities — front ends that have to hold up under real traffic, and the APIs,
crawlers and databases behind them. Angular, Next.js, Nest.js, Python. The fastest way to reach me
is email; the fullest picture is the portfolio.

<p align="center">
  <a href="https://merab-samkharadze-portfolio.vercel.app/"><img alt="Portfolio" src="https://raw.githubusercontent.com/MerabSamkharadze/MerabSamkharadze/main/assets/btn-portfolio.svg"></a>
  <a href="https://www.linkedin.com/in/merab-samkharadze-15301b131"><img alt="LinkedIn" src="https://raw.githubusercontent.com/MerabSamkharadze/MerabSamkharadze/main/assets/btn-linkedin.svg"></a>
  <a href="mailto:samkharadzemerab@gmail.com"><img alt="Email" src="https://raw.githubusercontent.com/MerabSamkharadze/MerabSamkharadze/main/assets/btn-email.svg"></a>
</p>

<p align="center"><sub>თბილისიდან, ქართულად და ინგლისურად · Tbilisi, Georgia</sub></p>
