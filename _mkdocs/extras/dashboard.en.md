---
widgets: [_ics, _share-card, dashboard]
---

# 🧭 Student Dashboard

!!! abstract "Why this page exists"
    The dashboard brings your learning path into one place: completed lessons,
    the final exam, the Replay trainer and the web journal. Everything is stored
    **only in your browser** (`localStorage`) and is never sent to a server.

!!! warning "Educational material, not financial advice"
    The dashboard helps you choose the next learning step. It does not judge live
    money readiness and does not guarantee profit.

<div id="student-dashboard" class="student-dashboard">
  <p>Loading dashboard...</p>
</div>

## How to use it

1. Mark pages as completed with the **Mark as read** button.
2. Pass the final exam with at least 80%.
3. Complete a few episodes in the Replay trainer.
4. Upload a CSV to the web journal to see discipline and results.
5. Come back here: the dashboard will suggest your next step.

## Reminders in your phone's calendar

A website cannot wake your phone, but a calendar can. Tap a button and open the downloaded file: the event is added with an alert.

<div class="fx-tool-actions">
  <button type="button" class="calc-button" data-ics="cards">📅 Flashcards: daily at 20:00</button>
  <button type="button" class="calc-button" data-ics="week">📅 Weekly review: Tuesday, 19:00</button>
</div>

Change the time or delete the event in the calendar itself. Tax deadlines are on the [tax calculator](../uz/tax-calculator.md#what-to-declare) page.

## Backup and moving to your phone

**Export JSON** saves the full journal, trade plans and drafts, strategy versions,
training queue, risk limits, page progress, exam, Replay, all 104 flashcards,
quiz scores, and tool settings. Import first shows the backup contents and
version; nothing is overwritten until you confirm the restore.

**Moving to another device:** export the JSON, send the file to yourself
(e.g. Telegram Saved Messages) and import it in the dashboard on the second
device — your entire progress moves over.

The dashboard shows the last backup date and reminds you after 30 days. It also
reports storage status and can ask the browser for persistent storage; the
browser makes the final decision.
