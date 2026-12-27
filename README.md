<p align="center"><a href="https://nj-burrito.github.io/QA-Wrap/"><img src="site/assets/banner.webp" width="960" alt="A checkout page carved in stone. Pay now is pressed and the slab breaks. Time runs back, the red crack returns to the key, and the slab turns round to show the finished bug report."></a></p>

<p align="center"><a href="https://nj-burrito.github.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/signature/nj-signature-dark.gif"><img src="docs/signature/nj-signature-light.gif" width="220" alt="Nader Alzghoul's signature"></picture></a></p>

# QA Wrap

**It broke. Here's the click.**

A free browser extension for people who test by hand. Press start and use the site as you normally would. QA Wrap records what happens, finds the click behind each failure, and writes a bug report with the steps, the request, the console errors and a picture.

[Website](https://nj-burrito.github.io/QA-Wrap/) · [Download](https://github.com/NJ-Burrito/QA-Wrap/releases/latest) · [Break a page and see](https://nj-burrito.github.io/QA-Wrap/#break) · [العربية](README.ar.md)

## What it hands you

| You clicked | The page sent | The server answered |
|---|---|---|
| **Pay now** | `POST /api/orders` | **500**, an error |

> **Steps to reproduce**
> 1. Typed “Lina Haddad” into Name
> 2. Typed “•••• 4242” into Card
> 3. **Clicked Pay now**

You can also replay the page as it was. Copy the report, save it, or file it.

## Get it

| Browser | How |
|---|---|
| Chrome | [Download the zip](https://github.com/NJ-Burrito/QA-Wrap/releases/latest), unzip it, open `chrome://extensions`, turn on Developer mode, press **Load unpacked** |
| Edge | [Microsoft Edge Add-ons](https://microsoftedge.microsoft.com/addons/detail/nidbfaeniiaagkecgkiapcebojbjfbha) |
| Firefox | [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/qa-wrap/), without screen recording |

The stores can be a version behind the release. Chrome and Edge are the tested browsers. The Opera listing is in review. **Safari is not packaged.**

## Your first report

1. Open the site you are testing and wake QA Wrap from the toolbar.
2. Press **Test this site**, or <kbd>Alt</kbd>+<kbd>Shift</kbd>+<kbd>Q</kbd>.
3. Test. A small bar counts the problems as they happen.
4. Press **Stop**, then **Copy report**.

No site at hand? **Open practice** in the popup starts Bug Hunt, a game of five short levels with faults to catch.

## Nineteen tools for the rest of the job

Once the recorder is running, the same small window also checks speed, links and accessibility, fills forms, tries awkward values and breaks requests on purpose.

| Capture | Check | Design | Break |
|---|---|---|---|
| Take a screenshot | Check accessibility | Design the values | Break a request |
| Record the screen | Check page speed | Try nasty values | Stress the layout |
| Check another size | Check the links | Fill the form | |
| Mask real data | Measure code coverage | Map the page | |
| | Check the fine print | Copy a locator | |
| | | Draw the flow | |
| | | Reverse-engineer the spec | |
| | | Send a request | |

## Where a report can go

- **Trackers:** Jira, GitHub, GitLab, Azure DevOps, Linear, YouTrack, Trello, Asana, ClickUp and Shortcut.
- **Files:** Markdown, HTML, Excel, a Playwright test, HAR, JUnit, CSV and more. Your notes can go to Word.
- **Coding agents:** [`qa-wrap-bridge`](https://www.npmjs.com/package/qa-wrap-bridge), a read-only MCP bridge, lets an agent read your sessions. See [helper/](helper/).

## What it does with your data

It keeps the session in your browser. There is no QA Wrap server, no account and no usage tracking. Nothing leaves your computer until you send it to Jira, a tracker or a webhook. The one automatic request asks GitHub for the latest version, and you can turn it off.

It sleeps until you wake it on a site. [Privacy](https://nj-burrito.github.io/QA-Wrap/privacy.html) · [Check it yourself](https://nj-burrito.github.io/QA-Wrap/trust.html) · [Report a security problem](SECURITY.md)

## Work on it

```sh
cd extension
npm ci --ignore-scripts
npm test          # the suites that need no browser window
npm run build     # dist/chrome and dist/edge, ready to load unpacked
```

| Folder | What is in it |
|---|---|
| [`extension/`](extension/) | the tool; start with [ARCHITECTURE.md](extension/ARCHITECTURE.md) |
| [`helper/`](helper/) | the MCP bridge |
| [`site/`](site/) | the website, with no build step on the server |
| [`identity/`](identity/) | logo, colours, and the source of the film above |

[How to contribute](CONTRIBUTING.md) · [What changed](extension/CHANGELOG.md) · [Help](https://nj-burrito.github.io/QA-Wrap/support.html)

---

Made by [Nader Alzghoul](https://nj-burrito.github.io/). [MIT licence](LICENSE); parts by others keep [their own](THIRD-PARTY-NOTICES.md).
