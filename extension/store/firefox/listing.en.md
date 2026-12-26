# Firefox Add-ons (AMO): listing text (English) for QA Wrap 3.11.0

Paste each block into the field named above it. Source of truth: `tools/store-packs-text.mjs`.

- **Name:** `QA Wrap`
- **Category:** Web Development (primary); Other (second, optional)
- **Privacy policy URL:** https://nj-burrito.github.io/QA-Wrap/privacy.html
- **Support URL:** https://github.com/NJ-Burrito/QA-Wrap/issues
- **Website / homepage:** https://nj-burrito.github.io/QA-Wrap/
- **Licence (if asked):** MIT
- **Price:** free

## Short description / summary (max 250 characters)

```
Free, local bug-report recorder for testers: each failure is linked to the click behind it, then filed to Jira in one press.
```

## Long description

```
You find a bug, and then you spend time rebuilding how you got there: the steps, the screenshot, the console, the request that failed. QA Wrap does that part while you test.

Record, explain, hand over.
- Record: wake it on the site you are testing, name what you are testing, press Start. It keeps your clicks, typing and navigation, the page's requests and the console in one timeline.
- Explain: when something fails it shows the click that caused it. Press Stop and the report is ready: a headline, the cause-and-effect chain, the screenshots, accessibility and speed findings, and a timeline you can scrub.
- Hand over: copy the report as Markdown, save it as files in a folder you choose, or file it to Jira with the project's own fields. Nine other trackers and seven chat destinations are there too, each only when you set it up and press the button.

New in 3.11.0
- NJ-Font, a new open typeface for Arabic and English, is now used in the extension, the reports it exports and the website.

New in 3.10.6
- Update works after a move: if the QA Wrap folder was moved, the updater asks the browser where it is now, or says what to do.
- No false failure: when the new files are already in the folder, Update reloads the extension instead of saying it did not finish.

New in 3.10.5
- With "AI writing" on (your own key), a Claude request now leaves room for the model's thinking, so a suggestion is not cut off and reported as unreadable.
- Settings > About shows Nader Alzghoul's animated signature.

New in 3.10.4
- Every extension page that opens in a tab now shows the QA Wrap mark as its tab icon instead of the browser's blank one.

New in 3.10.0
- Folder icons on Windows: Settings, Files, "Apply folder icons" gives the QA Wrap folder and each folder inside it (Screenshots, Recordings, Reports and the rest) its own icon in Explorer, sharp from the small list to extra large icons. Only folders change, never a file, and new folders get theirs after each save. It uses the update helper.
- The replay shows the page: "Watch the replay" opens one tab, and the page comes back with its styling, its direction, where it was scrolled and the size of the window, where it used to be bare text.
- Favourites fold: the Favourites section of the tool list folds and opens like "All tools", and remembers how you left it.

New in 3.9.4
- Saved files go where you chose: "Ask where to save each file" opens the Save dialog for every file, Cancel saves nothing, and a folder you picked is used from the popup, the side panel and the DevTools panel too.
- Evidence saves under any title: a session title or screenshot label carrying an invisible direction mark (common in Arabic text) made the browser refuse the file name. Those names are cleaned before the save.
- Side panel: the tools line up with the session cards, the Tools section is as tall as what it holds, and the profile chip fits the top bar while recording.

New in 3.9.3
- Store packages carry no updater of their own: the store updates QA Wrap.

New in 3.9.2
- Report headline: the report now opens with the session name you typed. The failure moves to a "What broke" row under it; a session with no name keeps the failure as its headline.
- Replay across pages: a session that moved across several pages now replays each page as it was at that moment, at its full length, with the red marks on the track.

New in 3.9.1
- Profile tab and top-bar chip: Profile has its own tab in Settings, with your name in English and in Arabic. Your picture and name show at the end of the top bar, in the language you use QA Wrap in. The picture stays on your computer.
- Network filter: the timeline no longer drowns in background noise (analytics beacons, blocked ad tags, cancelled requests, favicon and font misses). It is folded behind one line that counts it, never deleted, and every export keeps every request. A failure on your own site, a failure right after your action and a failed signed-in request are never hidden.
- Click labels: a recorded click carries the name of the button pressed, such as Clicked "Save" (button). Emails, phone numbers, card numbers and long digit runs are removed, and nothing is read from fields or passwords. One switch turns it off.

New in 3.9.0
- Your profile: set a name and, if you like, a picture. Every file you export ends with one small line (name, date, QA Wrap version) so the work can be traced to you. The name and picture stay on your computer.
- Sealed timeline: both download options can include the whole timeline as a readable Markdown file with your profile in it and a seal at the end. Verify file says whether it is intact or altered, and whose it is. The seal is tamper-evidence, not secrecy: the text stays readable, and anyone can edit a file and seal it again with their own key (the key fingerprint then differs).
- Performance indicators (KPI): a dashboard of time spent testing, page coverage and bugs filed per day and week, counted only from your own sessions on this device and only from notes you filed as a bug. Export it as a PDF.
- Films: an Arabic cut of the 40-second film and six short tutorials in English and Arabic, hosted on the website. Nothing loads until you press a link.

What it does not do
- It never uploads anything of its own. No server, no analytics, no remote code. Data leaves only when you press a button that names where it goes.
- It does not record password fields or cookie values into a session or an export.
- It can read every site from install (the browser says so on the install dialog), but it records only after you wake a window and press Start, and only for the focused tab.
- Finished sessions are deleted after 30 days by default; you can choose one day to a year, or never.

Also in the box: page harvest with verified locators and a Playwright page object, link checking, designed form values, request breaking, an accessibility scan (axe-core, bundled), Core Web Vitals, right-to-left and text-expansion stress (Arabic is a first-class case), screenshots and recordings with mark-up and redaction, a cookie editor, and exports to Markdown, JSON, HAR, Postman, JUnit and Excel.

Free and open source under the MIT licence. Interface in English and Arabic. Source: https://github.com/NJ-Burrito/QA-Wrap
```

## What's new in this version (short field, if the form has one)

```
Profile in its own Settings tab and in the top bar, a network filter that hides background noise but never a real failure, and click labels.
```

## Notes to reviewer

```
QA Wrap is a free, MIT-licensed, local-first QA tool. It needs no account and has no server.

How to try it in two minutes (no login):
1. Open https://nj-burrito.github.io/QA-Wrap/try/ (a practice page we host).
2. Click the QA Wrap toolbar button, accept the welcome notice, press Wake up, then Start.
3. Use the form on the practice page (fill a field, press Save changes), then press Stop in the toolbar popup.
4. The report shows the session timeline with each click and any failure beside the action that caused it. Press Copy report.

Why the broad host permission: A QA tool has to work on whatever site is under test, including intranet and staging hosts that cannot be listed in advance, so its page scripts are present on every site. They record nothing until the tester wakes that window and presses Start, and then only the focused tab. No data leaves the browser except on a button press that names the destination.
Remote code: none. Every script ships in the package; axe-core is vendored. No analytics, no telemetry, no server of ours.
Network: the extension makes no request of its own. The only egress is a button the tester presses to file or send a report to a tracker or webhook they configured, or a request they wrote in the API tool.
Source: https://github.com/NJ-Burrito/QA-Wrap (public). The package is the plain, unminified source; no bundler or minifier is used.
Firefox build: `node tools/build-browsers.mjs firefox` from `extension/` reproduces the package byte for byte; see store/FIREFOX-SOURCE-SUBMISSION.md in the repository. Recording, GIF and coverage need APIs Firefox does not implement, so those tools are absent and say so at runtime.
```
