# review-kit

Four instruction files with which an AI assistant checks your website or mobile app: is it clear what it
is, can a newcomer use it, do search engines and AI assistants see it, and how can people come across it.
Attach one file to a chat, write one sentence, get a report in plain language.

No terminal and no programming. For people who run a small product themselves: under what has to be fixed
there is a line you can forward to your developer.

- **What you need:** an assistant that can open links and look at pictures. The files are free; the
  assistant works on your own account and its limits.
- **What was tried:** each check once, with Claude, in December 2026, on the author's own public sites. Not
  tried: other assistants, a native mobile app.
- **What it is not:** a report is an assistant's opinion of what it could see. It can be wrong, and a good
  SEO report is no promise of a place in search or in an assistant's answers.

<!-- repo-only -->
**License:** [MIT](LICENSE) · [Русская версия](README.ru.md)

**Download:** [review-kit.zip](https://github.com/morgunovtech/review-kit/releases/latest/download/review-kit.zip)
— the four files and the guide in Russian as a page that opens in any browser.
<!-- /repo-only -->

## What it does

| File | The question it answers | What you give it |
|---|---|---|
| `product-review.md` | Is it clear from outside what this is, is everything the product says about itself true, does the main thing work | Links: the site, the pages in the App Store and Google Play, the social profiles. One sentence "what it is and for whom" in your own words |
| `ux-review.md` | Can a newcomer do the main action, and where do they stumble | Phone screenshots step by step, from the first screen to the result. For a site, also the link |
| `seo-geo-check.md` | Do Google, Yandex and AI assistants (ChatGPT, Claude, Perplexity) see the site | The address and the source of two or three pages — how to get it is below |
| `reach-check.md` | How the right people can come across you at all: search, assistants, a link from a friend, communities | The address and one sentence "who should come and do what" |

## How to run

1. Open [claude.ai](https://claude.ai) on a computer. Check that web search is on in the chat.
2. Start a new chat. Press the paperclip and attach one instruction file from the table above — the one
   you need. For `ux-review.md` attach the screenshots too.
3. Write the phrase from the table below and send it.
4. If the assistant asks something, answer. It asks once, everything at a time.

One check per chat. A second check is a new chat: the reports do not get in each other's way.

| Check | What to write |
|---|---|
| Product | "Look at my project by this instruction. Site: … App: … (links to the stores). In one sentence: … It works means: a person can …" |
| UX of a site | "Look at the site … by this instruction. It is … for … The main task: … Phone screenshots in order." |
| UX of an app | "Look by this instruction. This is the app … for … The main task: … Screenshots in order." |
| SEO and AI | "Check the site … by this instruction. The source of the home page and of the page … is in the attached files." |
| How people find you | "Look by this instruction. Site: … Who should come and do what: … Where they live and which languages they read: … Where we already are: …" |

## In which order

1. **Product** — needs no preparation, only links. Shows what to fix before everything else.
2. **UX** — the site and the app separately, one main task at a time. Two kinds of users (those who give
   and those who take, for example) are two runs.
3. **SEO and AI** — when the site already says what it should.
4. **How people find you** — last. Inviting people to a place where they stumble at the second step is
   wasted effort.

## How to take screenshots for the UX review

- Take them on a phone, not on a computer: most people will come from a phone.
- Walk the main task the way a newcomer would: from the very first screen, without signing in to your own
  account if it can be done without one.
- A screenshot of every step, in order, and always what is seen **after** the task is done.
- Good to add: an error screen, an empty list or a search with no results, the first launch of the app
  (permissions, sign-up).
- It usually comes to 6–12 screenshots. If they show phone numbers, addresses or photos of real people,
  paint them over or use test data: the screenshots go to the assistant's service.

## Page source for the SEO check

An assistant in a chat reads a page as text and does not see its service part — the title for the search
engine, the description, the markup, the link preview. Without it most technical checks land in "Not
checked": in a trial run without the source the assistant could make 5 technical checks of 24. So attach
the source of two or three pages — the home page and one or two important ones, a single item's card for
example — from the start. On a computer:

1. Open the page in the browser.
2. Press Ctrl+U (on a Mac ⌥⌘U). A tab with the code opens.
3. Select all (Ctrl+A), copy (Ctrl+C), paste into the chat. Or save it (Ctrl+S) and attach the file. On a
   Mac it is ⌘ instead of Ctrl: ⌘A, ⌘C, ⌘S.

The same goes for the site's three service files, if it has them: open the site's address with
`/robots.txt`, then with `/sitemap.xml` and with `/llms.txt` at the end, and save each. In a trial run with
the source of two pages but without these files, 12 technical checks of 24 were made.

If you did not attach them, the assistant asks itself — once. You may not send them at all: there will be
a report, a short one.

## What to do with the report

- **Start with the red.** 🔴 is what stops a person from doing the main thing, or where the product says
  something untrue. 🟠 gets in the way but does not stop. A dot is a small thing. The UX and reach
  reports have a section "First three" — start there. In the product report start with its first list of
  findings, what to fix before showing the product to anyone; in the SEO report, with the red findings.
- **Look at the red with your own eyes.** An assistant can be wrong. Sizes and contrast from a screenshot
  are an estimate, not a measurement. Open the screen in question and see whether it is so.
- **Hand it to the developer as it is.** In the product, UX and SEO reports every finding has a line "For the
  developer" — forward that; the reach report has it under what is fixed on the site. The SEO report ends with ready files and snippets, each with a note where it goes.
- **The section "Not checked" is your list.** It holds what the assistant could not see and how to check
  it by hand in one step.
- **The section "Only you"** holds what needs your accounts and decisions: the search engines' consoles,
  hosting settings, walking the path under your own login.
- **Go on in the same chat.** "Rewrite the texts for screen 3", "prepare the whole llms.txt", "say this to
  the developer in fewer words" — the assistant remembers the report.
- **If something is done on purpose**, say so: "this is deliberate". It is recorded once and not raised
  again in that chat.
- **After the fixes run the same check again** in a new chat. A new chat does not know the old one: list
  what is done on purpose in the first message. Compare what left the red.

## What the checks do not do

- They do not replace a living person. The UX report ends with a short script "check it with three
  people" — do it: three people who have not seen the product find what no assistant will.
- They do not install the app, do not sign up, do not see what happens between the screens or how fast
  things load.
- They do not see statistics, closed chats and groups, the search engines' consoles.
- They do not search the way your people do: the assistant's search may run from another country and not
  through Yandex. Type the three main phrases from the `reach-check.md` report yourself — in Google and in
  Yandex, where you are. And check the link preview simply: send the link to yourself in a messenger and
  look at what appeared.
- They give no marketing strategy. `reach-check.md` is a check of what can be looked at, not a promotion
  plan.
- They change nothing and write nowhere: they only read and report.

## Where this comes from

`seo-geo-check.md` is an adaptation of the check the author runs on his own sites every month.
`ux-review.md` and `product-review.md` are assembled from the rules he builds his web services and Telegram
bots by: one action has one name, numbers instead of adjectives, an error message says what happened and
what to do, a privacy promise matches what the product really does. `reach-check.md` is made of the same
checks, turned to the question "how will people learn about us".

The instructions are written in English so that different assistants read them the same way. The report
comes in the language you write in.

<!-- repo-only -->
## Privacy

The files are plain text: they collect nothing and send nothing. What you attach to a chat — the
instruction, screenshots, page source — goes to the assistant you chose, under its terms. Paint over
personal data in screenshots before you attach them.

## Tech stack

Markdown for the instruction files. Python 3 (standard library only) for the build and the check. No
dependencies, no server.

## Run locally

```bash
python3 build.py
```

Builds `dist/`: `review-kit.zip` (the four files and the Russian guide as one HTML page that needs no
network) and one `<name>.skill.zip` per check (`<name>/SKILL.md`) for assistants that take uploaded skills
— not tried there yet.

## Tests

```bash
python3 -I -B scripts/check.py
```

The check CI runs: every instruction file has its name and description, the archives hold what this
README says, the two READMEs have the same sections in the same order. Python 3.10 or newer.

## Deploy

None. Every version is a GitHub Release with the archives built from its commit.

## What it creates outside the repo

- SonarQube Cloud: the project `morgunovtech_review-kit`. The service's GitHub App analyses every
  repository of the account by itself; there is no config and no token in the repo. Teardown: delete the
  project on sonarcloud.io.

Nothing else: no bot, no key, no server, no DNS record, no hosted project. To remove the project, delete
the repository on GitHub — its releases go with it — and the SonarQube Cloud project.

---

Built by [Semyon Morgunov](https://s.morgunov.tech) with Claude Code as pair programmer.
<!-- /repo-only -->
