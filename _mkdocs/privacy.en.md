# Privacy

The site works without an account. Progress, answers, journal and trade drafts stay
in your browser's storage. But the site itself contacts several outside services.
Here is the full list: who, when and what is sent.

## Visit statistics

Visits are counted by GoatCounter. The script loads from `gc.zgo.at`, and the counts
go to `forex-toolkit.goatcounter.com`. Each count carries:

- the page address and title, or an action name from the table below;
- the address of the page you came from;
- the address parameters: everything after the `?` sign;
- the screen width and a flag saying whether a robot opened the page.

Like any website, GoatCounter also sees your IP address and browser. According to
[its own description](https://www.goatcounter.com/help/privacy), it does not store the
IP address: the statistics keep the country, language, browser and system. The counter
sets no cookies.

Besides page views, the site counts finished actions:

| Section | Which actions | Names in the counter |
|---|---|---|
| Calculators | calculated, checked aggregate risk, ran Monte Carlo | `calculator_completed`, `risk_exposure_completed`, `monte_carlo_completed` |
| Trade preparation | saved or opened a plan, saw a risk-limit warning, saved a strategy, checked a broker | `trade_plan_saved`, `trade_plan_opened`, `risk_limit_warning_shown`, `strategy_version_saved`, `broker_check_completed` |
| Journal | opened the sample, loaded trades, reviewed a trade, opened Monte Carlo, looked at the week, downloaded a report, opened the tax calculation | `journal_demo_opened`, `journal_import_completed`, `journal_quality_imported`, `trade_review_completed`, `journal_monte_carlo_opened`, `weekly_review_viewed`, `weekly_report_exported`, `journal_tax_summary_opened` |
| Learning | finished “First 15 minutes”, Replay, the exam, a training task, the readiness test, a chapter quiz, the roadmap check, the news simulator; answered in the pattern or position trainer | `first15_completed`, `replay_completed`, `exam_completed`, `training_task_completed`, `risk_profile_completed`, `chapter_quiz_passed`, `roadmap_diag_done`, `news_sim_completed`, `pattern_trainer_answered`, `position_management_answered` |
| Market data | opened the pair analytics; revealed the answer about strategies, pairs or overfitting | `market_analytics_viewed`, `strategy_ranking_revealed`, `multipair_answered`, `overfitting_revealed` |
| Dashboard | followed a suggestion, downloaded or restored a backup, asked the browser to keep the data | `dashboard_next_opened`, `backup_exported`, `backup_restored`, `storage_persistence_requested` |
| Page rating | pressed “yes” or “no” | `feedback_yes`, `feedback_no` |

Only the name of the action is sent. It contains no amounts, trades, currency pairs,
test answers or exam result.

**How to turn the counter off.** Add `#toggle-goatcounter` to the end of any page
address and reload the page once. A message with the word DISABLED appears: this browser
is no longer counted. An ad blocker usually works too. Everything else on the site
keeps working.

## Requests to other sites

| Site | When | What is sent |
|---|---|---|
| `mukhammadamir-akbarov.github.io` | always: the site itself lives here (GitHub Pages) | the page address |
| `fonts.googleapis.com`, `fonts.gstatic.com` | on every page | a request for Google fonts |
| `api.github.com` | on every page, once per tab | a request for the project's star count |
| `open.er-api.com` | on the home page: when it opens and every 5 minutes | a request for the euro rate, the same for everyone |
| `api.frankfurter.app` | in the pip and position calculators, if the live rate box is ticked | the two currencies of the chosen pair |
| `unpkg.com` | on pages with diagrams, such as the roadmap | a request for the program that draws the diagram |
| `telegram.org` | only on the [mini app](tools/mini-app.md) page | a request for the script that links the page with Telegram |
| `giscus.app` | when you scroll down to the comments at the bottom of a page | the page address |

Each of these sites sees your IP address and browser. Your deposit, lot, risk and any
rate you typed in yourself are not sent anywhere.

In the [pip calculator](tools/pip-calculator.md) the live rate box is ticked from the
start; in the [position calculator](tools/position-calculator.md) you tick it yourself.
Without the tick, the rate comes from a table on the page itself.

**Comments are on.** giscus displays them, and they are stored in GitHub Discussions. To
write one, you sign in with GitHub. Everyone can see the comment under your account name,
and GitHub's policy applies to it.

**Links and “Share”.** Broker, regulator and source sites open only when you click a
link. “Send via Telegram” at the bottom of pages is also a plain link: it passes the page
address and title to Telegram, and you choose who gets them. You send the result picture yourself, to wherever you choose.

## Offline use and reminders

On your first visit the site saves the main pages and calculators in the browser, and
after that every page you open. This is how it works [offline](offline.md). These copies
stay on your device.

Flashcard reminders are off until you turn them on at the
[flashcards](tools/flashcards.md) page. They have no server: the browser checks the date
itself when you open the site.

## What is stored in the browser

Anyone who uses your browser can see these records.

| What | Keys |
|---|---|
| **Learning**: pages read, study days, quizzes, the exam, the roadmap diagnostic, “My progress”, trainer records | `fx-progress-v1`, `fx-activity-v1`, `fx-quiz-v1`, `forex_quiz_best`, `forex_exam_…`, `forex_first15_v1`, `forex_onboarding_v1`, `forex_challenge_v1`, `forex_replay_stats`, `ftk_roadmap_diag_v1`, `ftk-progress-…`, `ftk_…_best` |
| **Flashcards and mistakes**: what you have learned, the day streak, mistakes from tests, the training queue | `ftk-flash-…`, `forex_mistake_cards_v1`, `forex_training_queue_v1` |
| **Trades**: the whole journal, its summary, risk history, plans, strategies | `forex_journal_…`, `forex_trade_drafts_v1`, `forex_strategy_playbooks_v1` |
| **Calculations and checks**: calculator settings and the journal amounts used in them, the last risk of ruin, the readiness test result, your “Am I ready for a live account?” attempts and the starting demo deposit, the count of pre-trade checks | `forex_tool_settings_v1`, `ftk-mc-last`, `forex_risk_profile_v1`, `ftk-readiness-tries`, `ftk-pretrade-…` |
| **Service data**: the date of the last backup, Uzbek Cyrillic or Latin script | `forex_data_meta_v1`, `fx-uz-script` |
| **Small marks**, not included in the backup: reminders, page ratings, the menu hint, the “Open the site in your browser” banner, the theme, the counter switch, the comments sign-in | `ftk-remind-…`, `fx-feedback:…`, `fx_menu_seen_v1`, `ftk-tg-banner`, `__palette`, `skipgc`, `giscus-session` |

## How to download a copy and delete the data

1. **Download.** In the [dashboard](extras/dashboard.md), press “Export JSON”. The file
   includes everything in the table except the last row. It is not encrypted and holds
   your whole journal, so do not publish it.
2. **Restore.** In the same place, press “Import JSON” and choose that file.
3. **Delete the learning data.** In the same place, press “Clear dashboard data”. This
   erases exactly what goes into the backup. Only the file can bring it back.
4. **Delete everything.** In the browser settings, find site data and delete it for
   `mukhammadamir-akbarov.github.io`. The small marks and the pages saved for offline use
   disappear along with the records.

Feedback and comments on GitHub are not deleted this way: remove them on GitHub itself.
