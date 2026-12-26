<div align="center">

# 🧪 QA-Wrap: free open-source bug report extension for QA testers

### Test the page. Get the bug report.

### 🔒 Nothing leaves your computer until you send it to Jira, a tracker or a webhook.

<p align="center">
  <a href="https://nj-burrito.github.io/QA-Wrap/"><img src="https://img.shields.io/badge/website-nj--burrito.github.io%2FQA--Wrap-FF8A6E?labelColor=15181B" alt="website: nj-burrito.github.io/QA-Wrap"></a>
  <a href="https://github.com/NJ-Burrito/QA-Wrap/actions/workflows/ci.yml"><img src="https://github.com/NJ-Burrito/QA-Wrap/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT-FF8A6E?labelColor=15181B" alt="licence: MIT"></a>
  <a href="#install"><img src="https://img.shields.io/badge/Chrome-116%2B-FF8A6E?labelColor=15181B&logo=googlechrome&logoColor=FF8A6E" alt="Chrome: 116+"></a>
</p>

<details>
<summary>🏷️ More badges</summary>

<p align="center">
  <a href="https://microsoftedge.microsoft.com/addons/detail/nidbfaeniiaagkecgkiapcebojbjfbha"><img src="https://img.shields.io/badge/Edge-Add--ons-FF8A6E?labelColor=15181B&logo=microsoftedge&logoColor=FF8A6E" alt="Edge: Add-ons"></a>
  <a href="https://addons.mozilla.org/firefox/addon/qa-wrap/"><img src="https://img.shields.io/badge/Firefox-Add--ons-FF8A6E?labelColor=15181B&logo=firefoxbrowser&logoColor=FF8A6E" alt="Firefox: Add-ons"></a>
  <a href="https://www.npmjs.com/package/qa-wrap-bridge"><img src="https://img.shields.io/badge/npm-qa--wrap--bridge-FF8A6E?labelColor=15181B&logo=npm&logoColor=FF8A6E" alt="npm: qa-wrap-bridge"></a>
  <a href="https://registry.modelcontextprotocol.io/v0/servers?search=qa-wrap-bridge"><img src="https://img.shields.io/badge/MCP-Registry-FF8A6E?labelColor=15181B" alt="MCP: Registry"></a>
  <a href="README.ar.md"><img src="https://img.shields.io/badge/Arabic%20%2B%20English-first--class-FF8A6E?labelColor=15181B" alt="Arabic + English: first-class"></a>
  <a href="https://github.com/NJ-Burrito/QA-Wrap/stargazers"><img src="https://img.shields.io/github/stars/NJ-Burrito/QA-Wrap?style=social" alt="Stars"></a>
</p>

</details>

**QA-Wrap is a free, open-source bug report extension for QA testers.** It records a manual test session in Chrome, Edge or Firefox, links every failure to the action that caused it, and writes the bug report for you, ready for Jira. A local-first, open-source alternative to Jam, Marker.io and BugHerd for manual and exploratory testing. No account, no server. [العربية](README.ar.md)

By [Nader Alzghoul (NJ-Burrito)](https://nj-burrito.github.io/), an AI QA automation engineer in Amman, Jordan.

[![QA-Wrap: a coral thread runs from the pressed button to the failed request and sews the bug report](site/assets/banner.gif)](https://nj-burrito.github.io/QA-Wrap/)

<p align="center"><a href="https://nj-burrito.github.io/"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/signature/nj-signature-dark.gif">
  <img src="docs/signature/nj-signature-light.gif" alt="Nader Alzghoul's signature" width="360">
</picture></a></p>

🌐 [Website](https://nj-burrito.github.io/QA-Wrap/) · ⬇️ [Download](https://github.com/NJ-Burrito/QA-Wrap/releases/latest) · 📥 [Get it](#get) · ⚖️ [Compare](#compare) · ❓ [FAQ](#faq) · 🚀 [Install](#install) · ✨ [New](#new) · 🔄 [Updates](#updates) · 🔒 [Privacy](#privacy) · 🧰 [More tools](#about)

</div>

**Install:** Edge and Firefox in one click from [Edge Add-ons](https://microsoftedge.microsoft.com/addons/detail/nidbfaeniiaagkecgkiapcebojbjfbha) or [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/qa-wrap/). Chrome, one line to fetch the release, then **Load unpacked** ([steps](#install)):

```bash
gh release download --repo NJ-Burrito/QA-Wrap --pattern "qa-wrap-*-chrome.zip"
```

## ⚡ In 10 seconds

- 🎯 **What:** a browser extension that records your test and writes the bug report.
- 🙋 **Why you:** you test web pages and are tired of retyping steps and hunting for the click behind each failure.
- 🔒 **Safe:** everything stays on your computer until you send it to Jira, a tracker or a webhook.

<a id="get"></a>

## 📥 Get QA-Wrap

| | Where | Status |
| --- | --- | --- |
| 🦊 **Firefox** | [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/qa-wrap/) | ✅ Live (3.9.3; 3.11.0 to follow) |
| 🟢 **Chrome** | [GitHub release zip](https://github.com/NJ-Burrito/QA-Wrap/releases/latest) ([steps](#install)) | ✅ Live (3.11.0; not in the Chrome Web Store) |
| 🔷 **Edge** | [Microsoft Edge Add-ons](https://microsoftedge.microsoft.com/addons/detail/nidbfaeniiaagkecgkiapcebojbjfbha) | ✅ Live (3.9.2; 3.11.0 to follow) |
| 🎭 **Opera** | Opera add-ons | ⏳ Not public yet (in moderation since 2026-10-23); use the `opera` zip from the release meanwhile |
| 🤖 **MCP bridge** (npm) | [qa-wrap-bridge](https://www.npmjs.com/package/qa-wrap-bridge) 0.1.0 | ✅ Live |
| 📚 **MCP Registry** | [io.github.NJ-Burrito/qa-wrap-bridge](https://registry.modelcontextprotocol.io/v0/servers?search=qa-wrap-bridge) | ✅ Live |

Also submitted: Glama, mcpservers.org, mcp.directory, [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers/pull/17378) and [Cline marketplace](https://github.com/cline/mcp-marketplace/issues/3206), all waiting for review.

## 🛠️ What it does

- 🎬 **Records a session**: you press Start, test as usual, press Stop. Clicks, typing (sensitive values removed), page errors and network failures are kept in order.
- 🔗 **Links each failure to its cause**: the report shows the action just before every problem.
- 📝 **Writes the report**: one press copies a ready bug report (title, steps, what happened, evidence). Sending to Jira and other trackers is one button away.
- 📁 **Saves where you choose**: screenshots, recordings and exports go into one tidy tree (`QA Wrap/Screenshots/<test> <date>/…`), in Downloads, in a subfolder you name, or in any folder you pick. "Ask where to save each file" opens the Save dialog every time.
- 🗂️ **Folder icons on Windows**: one press in Settings gives the QA Wrap folder and each category folder its own icon in Explorer.
- 🌍 **Arabic and English**, right to left where it should be.

🎞️ See QA-Wrap in action · 40 s: [English](https://nj-burrito.github.io/QA-Wrap/media/qa-wrap-commercial-40s.mp4) · [العربية](https://nj-burrito.github.io/QA-Wrap/media/qa-wrap-commercial-40s-ar.mp4)

🎬 Six more films, each in English and Arabic, on the [website](https://nj-burrito.github.io/QA-Wrap/#films): Every Moment, Kept · One Report, Every Desk · Show It, Don't Describe It · The Whole Toolbox · Yours, and Sealed · Your Language, Your Numbers, Your Agent.

<a id="new"></a>

## ✨ New in 3.11.0

- 🔤 **A new typeface:** [NJ-Font](https://github.com/NJ-Burrito/NJ-Font), a new open typeface for Arabic and English, is now used in the extension, the reports it exports and the website.

## ✨ New in 3.10.6

- 📁 **Update works after a move:** if the QA Wrap folder was moved, the updater asks the browser where it is now, or says what to do.
- 🔄 **No false failure:** when the new files are already in the folder, Update reloads the extension instead of saying it did not finish.

## ✨ New in 3.10.5

- ⌨️ **Typing stays in view:** The view follows what you type: a long note, and a text label on a screenshot, keep the words being written in sight, in Arabic and English. The label's box grows with the text and stays on the image.
- 🤖 **AI suggestion:** With "AI writing" on (your own key), a Claude request now leaves room for the model's thinking, so a suggestion is not cut off and reported as unreadable.
- ✍️ **Signature:** Settings > About shows Nader Alzghoul's animated signature.

## ✨ New in 3.10.4

- 🖼️ **Tab icon:** every extension page that opens in a tab now shows the QA Wrap mark instead of the browser's blank icon.
- 🔐 **Site 404 page:** it gets the same Content-Security-Policy and referrer policy as every other page.

## ✨ New in 3.10.3

- 🔐 **Security:** the helper's web server dependencies (hono 4.13.20, @hono/node-server 2.1.11) close seven advisories; the repository now has a SECURITY.md (private vulnerability reporting is on) and a CODEOWNERS file.

## ✨ New in 3.10.2

- 🔍 **Folder icons show the new art at once:** each icon file carries a fingerprint of its content, so Explorer's icon cache can no longer show an older, blurred copy; the largest image is drawn at 256 px.
- 🔈 **Save every file works on silent recordings:** sound is only exported from clips recorded with "Tab sound" or "Mic", so a silent clip no longer reports a sound that could not be decoded.

## ✨ New in 3.10.1

- 🔍 **Folder icons are sharp in large views:** each icon carries a 512 px image, so a screen scaled to 125 % or more no longer stretches a smaller one.
- 🗂️ **Folder icons are on by default:** they appear after each save and each update, on the Save into folder and the QA Wrap tool folder too. "Restore plain folders" in Settings turns them off.

## ✨ New in 3.10.0

- 🗂️ **Folder icons on Windows.** Settings, Files, "Apply folder icons" gives the QA Wrap folder and each folder inside it (Screenshots, Recordings, Reports and the rest) its own icon in Explorer, sharp from the small list to extra large icons. Only folders change, never a file, and new folders get theirs after each save. It uses the update helper.
- 🎞️ **The replay shows the page.** "Watch the replay" opens one tab, and the page comes back with its styling, its direction, where it was scrolled and the size of the window, where it used to be bare text.
- ⭐ **Favourites fold.** The Favourites section of the tool list folds and opens like "All tools", and remembers how you left it.

## ✨ New in 3.9.4

- 📁 **Saved files go where you chose.** "Ask where to save each file" opens the Save dialog for every file, Cancel saves nothing, and a folder you picked is used from the popup, the side panel and the DevTools panel too.
- 🖼️ **Evidence saves under any title.** A session title or screenshot label carrying an invisible direction mark (common in Arabic text) made the browser refuse the file name; the screenshot then landed loose in Downloads or was lost.
- 📐 **Side panel.** The tools line up with the session cards, the Tools section is as tall as what it holds, and the profile chip fits the top bar while recording.

## ✨ New in 3.9.3

- 📦 **Store builds update through the store.** The Edge, Firefox and Opera packages carry no updater of their own.

## ✨ New in 3.9.2

- 🏷️ **The report names itself.** Its headline is the session name you typed; the failure moves to a "What broke" row.
- ⏪ **Replay across pages.** A session that moved between pages replays the page as it was, with its real length and the red marks on the track.
- 🎬 **Six new films**, each in English and Arabic, played in the page on the [website](https://nj-burrito.github.io/QA-Wrap/#films).

## ✨ New in 3.9.1

- 🪪 **Profile tab and top-bar chip.** Profile has its own tab in Settings, with your name in English and in Arabic. Your picture and name show at the end of the top bar, in the language you use QA-Wrap in. The picture stays on your computer.
- 🧹 **Network filter.** The timeline no longer drowns in background noise (analytics beacons, blocked ad tags, cancelled requests, favicon and font misses). It is folded behind one line that counts it and never deleted, and every export keeps every request. A failure on your own site, a failure right after your action and a failed signed-in request are never hidden.
- 🖱️ **Click labels.** A recorded click carries the name of the button pressed, such as `Clicked "Save" (button)`. Emails, phone numbers, card numbers and long digit runs are removed, and nothing is read from fields or passwords. One switch turns it off.

## ✨ New in 3.9.0

- 🪪 **Your profile.** It has its own **Profile** tab in Settings: your picture and your name in English and in Arabic. They show in the top bar (the name in the language you use, and a small card with both names and Edit profile when you hover or tab to it). Every file you export ends with one small line (name, date, QA-Wrap version) so the work can be traced to you, with the name for that file's language. The name and the picture stay on your computer; nothing is sent anywhere.
- 📄 **Sealed timeline (Markdown).** Both download options can now include the whole timeline as a readable `.md` file with your profile in it and a seal block at the end.
- 🔎 **Verify file.** Pick a sealed file and QA-Wrap says whether it is **intact** or **altered**, who sealed it, and the key fingerprint, and whether that key belongs to this install.
- 📊 **Performance indicators (KPI dashboard).** Time spent testing per day, week and site, page coverage (tested against not tested), bugs filed per day and week, bugs by severity, sessions and average session length. Counted only from your own sessions on this device, and bugs are only the notes you filed as a bug. **Export as PDF** carries your profile line. Arabic and English, right to left where it should be.
- 🎞️ **Films in both languages.** The 40-second film now has an Arabic cut with Arabic narration and words, plus six short tutorials (record a session, trace a failure to the click, notes and bugs, export and seal, profile and fine print, the KPI dashboard), each in English and Arabic. The films are hosted on the [website](https://nj-burrito.github.io/QA-Wrap/#tutorials); a press opens the file, and nothing loads before you press.

**What the seal is, and is not.** It is tamper-evidence, not secrecy. The text stays readable, and the seal shows that it has not changed since the key in the file signed it. It does not prove the name is true: anyone can edit a file and seal it again with their own key, which gives a different fingerprint. Compare the fingerprint with one you already trust.

<a id="compare"></a>

## ⚖️ QA-Wrap vs Jam, Marker.io, BugHerd and Bird Eats Bug

All five report a bug from the browser. They differ in what it costs to start, whether you can read the code, and where the recording lives.

| Tool | 💸 Cost to start | 📖 Source code | 📍 Where the recording lives |
| --- | --- | --- | --- |
| **QA-Wrap** | Free, no account | Open (MIT) | Your browser, until you send it to Jira, a tracker or a webhook |
| Jam | Free plan, paid plans | Not open source | Jam's cloud |
| Marker.io | Trial, then paid | Not open source | Marker.io's cloud |
| BugHerd | Trial, then paid | Not open source | BugHerd's cloud |
| Bird Eats Bug | Free plan (15 uploads a month), paid plans | Not open source | Bird Eats Bug's cloud |

From each tool's own home and pricing pages, read on 24 October 2026. Plans change, so check their pages.

- 🏠 Pick a hosted tool when your team wants share links anyone can open.
- 🔒 Pick QA-Wrap when the recording has to stay on the tester's machine, or when you want to read and change the code.

📄 [The full comparison](https://nj-burrito.github.io/QA-Wrap/alternatives.html)

<a id="faq"></a>

## ❓ Questions

- 💸 **Is QA-Wrap free?** Yes. No paid plan, no account, MIT licence.
- ⚖️ **Is it a free alternative to Jam, Marker.io or BugHerd?** Yes, when the recording has to stay on your machine. Those are hosted services that share reports through their cloud. QA-Wrap has no server.
- 🎫 **Does it file bugs to Jira?** Yes. File to Jira drafts the summary, maps severity to a Jira priority and lists what is sent and what is not. Other trackers and webhooks are set up in Settings.
- 🌐 **Which browsers?** Chrome and Edge are the tested browsers (Chrome 116 or newer). Edge users install it from [Microsoft Edge Add-ons](https://microsoftedge.microsoft.com/addons/detail/nidbfaeniiaagkecgkiapcebojbjfbha), Firefox users from [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/qa-wrap/) (Firefox has no tab capture, so screen recording is off there).
- 🤖 **Can a coding agent read the reports?** Yes, through [qa-wrap-bridge](https://www.npmjs.com/package/qa-wrap-bridge), a read-only MCP bridge. It stays off until you turn on Agent bridge in Settings.
- 🌍 **Arabic?** Yes. The interface and the reports come in English and Arabic.

<a id="install"></a>

## 🚀 Install (about 3 minutes, once)

The Chrome install loads the release zip by hand because QA-Wrap is not in the Chrome Web Store. Chrome only allows that with **Developer mode** switched on. It is a normal Chrome switch and installs nothing by itself.

You need a Chromium browser at version 116 or newer. Chrome and Edge are the tested browsers; the others below work the same way. Windows, Mac and Linux are supported.

<details>
<summary>🌐 Other browsers (Edge, Brave, Opera, Vivaldi, Arc, Yandex, Firefox, Safari)</summary>

| Browser | Zip to download (under **Assets**) | Where "Load unpacked" is | One-time updater step |
| --- | --- | --- | --- |
| Chrome | `qa-wrap-VERSION.zip` | `chrome://extensions`, **Developer mode**, **Load unpacked** | `updater` folder: `install.cmd` or `install.sh` |
| Edge | `qa-wrap-VERSION-edge.zip` | `edge://extensions`, **Developer mode** (left menu), **Load unpacked** | same |
| Brave | `qa-wrap-VERSION-brave.zip` | `brave://extensions`, **Developer mode**, **Load unpacked** | same |
| Opera | `qa-wrap-VERSION-opera.zip` | `opera://extensions`, **Developer mode**, **Load unpacked** | same |
| Opera GX | `qa-wrap-VERSION-operagx.zip` | `opera://extensions`, **Developer mode**, **Load unpacked** | same |
| Vivaldi | `qa-wrap-VERSION.zip` | `vivaldi://extensions`, **Developer mode**, **Load unpacked** | same |
| Arc | `qa-wrap-VERSION.zip` | `arc://extensions`, **Developer mode**, **Load unpacked** | same |
| Yandex Browser | `qa-wrap-VERSION.zip` | `browser://extensions`, **Developer mode**, **Load unpacked** | same |
| Chromium | `qa-wrap-VERSION.zip` | `chrome://extensions`, **Developer mode**, **Load unpacked** | same |
| Firefox | `qa-wrap-VERSION-firefox.zip` | `about:debugging#/runtime/this-firefox`, **Load Temporary Add-on**, pick `manifest.json` | same, once the add-on runs (see below) |
| Safari | none | needs a Mac with Xcode | not available |

The updater step registers itself for every browser it finds on your computer and tells you which. Each browser updates to its own zip, so an Edge install never receives the Firefox build.

**Firefox:** install from [Firefox Add-ons](https://addons.mozilla.org/firefox/addon/qa-wrap/); it stays installed and updates itself. The table zip still works for testing, but it loads only until Firefox restarts.

**Safari is not packaged.** It needs a Mac with Xcode to turn the build into an app (`xcrun safari-web-extension-converter`), and one-press update is not available there.

</details>

1. Open the [latest release](https://github.com/NJ-Burrito/QA-Wrap/releases/latest).
2. Under **Assets**, click the zip for your browser from the table (the Chrome one is **qa-wrap-VERSION.zip**). It lands in your Downloads folder.
3. Make a folder where it can stay, for example `C:\QA-Wrap`. **Do not use Downloads**: if the folder is deleted, QA-Wrap disappears from Chrome.
4. Right-click the zip, choose **Extract All...**, pick that folder, press **Extract**. Open the folder and check that `manifest.json` is directly inside it.
5. In Chrome, type `chrome://extensions` in the address bar and press Enter.
6. Top right, switch **Developer mode** on.
7. Press **Load unpacked**, choose the folder from step 3, press **Select Folder**. QA-Wrap appears in the list.
8. Turn on automatic updates (once), so updates install by themselves. Open the folder from step 3, then open the folder called `updater` inside it.
   - **Windows**: double-click **install.cmd**. A black window shows five short steps in English and Arabic and says Done.
   - **Mac or Linux**: open the Terminal app, type `bash ` (with a space after it), drag the file **install.sh** from the `updater` folder into the Terminal window, press Enter.
   - It needs no admin rights and installs nothing else. It is safe to run twice.
9. Click the puzzle-piece icon in the Chrome toolbar and the pin next to **QA-Wrap**. Open any page, press the QA-Wrap icon, then **Wake up**, name what you are testing, **Start**, and **Stop** when done.

Chrome may show "Disable developer mode extensions" when it starts. Press the **X**; do not press Disable.

**Keep the folder where it is.** The update replaces the files in that same folder, so QA-Wrap keeps its identity and everything you recorded.

<a id="updates"></a>

## 🔄 How updates work

Each time Chrome starts (and then once a day), QA-Wrap asks GitHub whether a newer release exists. It sends nothing about you or your tests. If there is one, a small **Update** card appears in the QA-Wrap popup and in Settings. It never blocks you.

- **Update**: Chrome asks once for permission to talk to the updater from step 8. Allow it, and QA-Wrap downloads the release, checks it, swaps the files in your folder (keeping one backup copy beside it, and rolling back by itself if anything fails), reloads, and opens "What's new in this version". You do nothing else.
- **Not now**: the card stays away until the next Chrome start or the next version.
- Your sessions, recordings, notes and settings are stored in your Chrome profile, not in the extension folder, so an update never touches them.
- Skipped step 8, or declined the permission? Update then downloads the zip and shows three steps: extract it over the same folder, open `chrome://extensions`, press **Reload** on QA-Wrap.

<details>
<summary>🔑 Optional: forks and private mirrors</summary>

*Optional, for forks and private mirrors.* If you run QA-Wrap from a private fork, GitHub hides its releases from anyone not signed in, so the check stays silent unless you give it a key. In QA-Wrap **Settings > Check for updates**, paste a read-only GitHub token (a fine-grained token with *Contents: read-only* on that repository). The public repository needs no token. It stays in your browser profile, is shown masked, and is sent only to GitHub. Remove it any time. The check can be switched off in the same place.

</details>

<a id="privacy"></a>

## 🔒 Privacy

- Everything QA-Wrap records stays in your browser on your computer.
- Nothing is sent anywhere until you press a button that says so (for example Send to Jira).
- The one automatic request is the update check above: a plain read of the release list at `api.github.com/repos/NJ-Burrito/QA-Wrap`, with no cookies and no personal data.
- Passwords, tokens and similar values are removed from what is recorded.
- Your profile name and picture stay on this computer. The picture appears only inside a sealed timeline you export yourself. The seal is tamper-evidence, not secrecy: it does not hide the text.

Details: [PRIVACY.md](extension/PRIVACY.md) ([العربية](extension/PRIVACY.ar.md)).

## 🆘 Problems?

Open an issue in this repository, or see the portfolio at https://nj-burrito.github.io.

<details>
<summary>👩‍💻 For developers</summary>

Run from source: `chrome://extensions` > Developer mode > **Load unpacked** > pick `extension/`. Tests: `cd extension && npm test`. Release zip: `npm run release:zip` (writes `dist/qa-wrap-<version>.zip`). Pushing a tag `vX.Y.Z` that matches `extension/manifest.json` publishes the release through `.github/workflows/release.yml`. The release attaches `qa-wrap-<version>-<dist>.zip` plus `.sha256` for every browser build, and `qa-wrap-<version>.zip` (the Chrome build) as the alias older installs look for. The updater host is `extension/updater/` (PowerShell on Windows, bash on Mac and Linux; `install.cmd` and `install.sh` register it for each browser found).

| Folder | What is in it |
| --- | --- |
| [extension/](extension/) | The product (Chrome MV3; Edge takes the same package). |
| [identity/](identity/) | The mark, palette, tokens and lockups, all generated from `tools/`. |
| [deliverables/](deliverables/) | The tutorial films, recorded from the product. |

</details>

<a id="about"></a>

## 👤 About

- 🎯 **What it is:** a free browser extension for manual testers. It records a test session and writes the bug report.
- 🙋 **Who made it:** Nader Alzghoul, a QA automation engineer in Amman, Jordan.
- 📜 **Licence:** MIT. The source is public and third-party parts keep their own licences.
- ✉️ **Contact:** naderalzghoulbusiness@gmail.com

- 💼 [Portfolio](https://nj-burrito.github.io/): Nader's work and projects, with the contact section
- 📦 [NJ-Kit](https://nj-burrito.github.io/NJ-Kit/): a working method in 63 skills
- 🪪 [Profile-Wrap](https://nj-burrito.github.io/Profile-Wrap/): your profile as a page
- 📄 [Business-Wrap](https://nj-burrito.github.io/Business-Wrap/): evidence in, one document in two languages
- ⚡ [NJ-Whip](https://nj-burrito.github.io/NJ-Whip/): an on-screen whip for Windows
- 🧹 [NJ-Flush](https://nj-burrito.github.io/NJ-Flush/): free Windows RAM cleaner
- 🗂️ [NJ-Sort](https://nj-burrito.github.io/NJ-Sort/): keeps Windows desktop icons where you put them, even after File Explorer restarts
- 🖼️ [NJ-Wallpaper](https://nj-burrito.github.io/NJ-Wallpaper/): a light live wallpaper for Windows: your video or picture behind the icons, with a seasonal pet that only pretends
- 🎩 [NJ-Camera](https://nj-burrito.github.io/NJ-Camera/): webcam effects for Windows: 253 hats, glasses, rooms and looks, several at once, for calls, streams and recordings
- 🔤 [NJ-Font](https://nj-burrito.github.io/NJ-Font/): four free font families for Arabic and Latin, built from open fonts
- 🎞️ [Story-Wrap](https://nj-burrito.github.io/story-wrap/): Arabic animated story reels, [source on GitHub](https://github.com/NJ-Burrito/Story-Wrap)
- 🐙 [GitHub](https://github.com/NJ-Burrito): the source and all the open repositories
- 🔗 [LinkedIn](https://www.linkedin.com/in/nader-alzghoul): Nader's profile

---

Copyright (c) 2026 Nader Alzghoul. Released under the [MIT licence](LICENSE). Third-party components keep their own licences: see [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
