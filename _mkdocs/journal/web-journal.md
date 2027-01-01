---
widgets: [account-compare, journal, journal-money, journal-report, journal-entry]
---

# 📊 Веб-журнал сделок

!!! abstract "Что делает этот инструмент"
    Загрузи CSV-журнал или HTML-отчёт MT5 — браузер сразу посчитает Win Rate, Profit Factor, P&L,
    результат в R, максимальную просадку и дисциплину. Можно фильтровать сделки
    по датам, паре, направлению и соблюдению правил.

    Планы из экрана «Перед сделкой» появляются здесь автоматически. Их можно
    провести по статусам **План → Открыта → Закрыта**, разобрать после закрытия
    и передать статистику в персональный Monte Carlo.

    Файла нет? Закрытую сделку можно записать вручную: форма сразу под загрузкой.
    У сделок из MT5 отметь, торговал ли ты по правилам и с какой эмоцией.

    Перед импортом журнал показывает качество данных: корректные и проблемные
    строки, дубликаты, неизвестные колонки и первые 10 записей. Отчёт за неделю
    или месяц собирает результат в USD/UZS/R, дисциплину и следующую задачу.

!!! tip "Приватность"
    Файл обрабатывается **только в твоём браузере**. Он не загружается на сервер
    и сохраняется локально, чтобы журнал восстановился при следующем открытии.

Поддерживаются оба формата проекта: расширенный
[`trading-journal-template.csv`](https://github.com/MukhammadAmir-Akbarov/forex-toolkit/blob/main/journal/trading-journal-template.csv)
и короткий CSV, который создаёт `forex-journal`, а также HTML-отчёт MT5.

Чтобы получить отчёт: **MT5 → View → Toolbox → History → правый клик →
Report → HTML**. Перед загрузкой проверь, что в отчёте нет данных, которыми
не хочешь делиться; инструмент всё равно обрабатывает файл только локально.

Через терминал тот же импорт доступен командой:

```bash
forex-journal import-mt5 report.html --out journal/mt5-trades.csv
```

<div class="journal-widget" id="journal-widget">
  <div class="journal-drop" id="journal-drop">
    <strong>Перетащи CSV или MT5 HTML сюда</strong>
    <div class="journal-actions">
      <label class="journal-button" for="journal-file">Выбрать файл</label>
      <input id="journal-file" type="file" accept=".csv,.html,.htm,.xls,text/csv,text/html" hidden>
      <button class="journal-button secondary" id="journal-demo" type="button">Открыть демо</button>
      <button class="journal-button secondary" id="journal-clear" type="button">Очистить данные</button>
    </div>
    <p class="journal-file-name" id="journal-file-name">Файл ещё не выбран</p>
    <p class="journal-status" id="journal-status" aria-live="polite"></p>
    <p class="journal-privacy">🔒 Данные остаются на этом устройстве.</p>
  </div>
  <div class="journal-error" id="journal-error" role="alert"></div>
  <div id="journal-entry"></div>

  <div class="journal-dashboard" id="journal-dashboard">
    <div class="journal-filters">
      <label>С даты<input id="journal-from" type="date"></label>
      <label>По дату<input id="journal-to" type="date"></label>
      <label>Пара<select id="journal-pair"><option value="">Все</option></select></label>
      <label>Направление
        <select id="journal-direction">
          <option value="">Все</option><option value="long">Long</option><option value="short">Short</option>
        </select>
      </label>
      <label>Правила
        <select id="journal-rules">
          <option value="">Все</option><option value="yes">Да</option><option value="no">Нет</option>
        </select>
      </label>
      <label>Счёт
        <select id="journal-account">
          <option value="">Все</option><option value="demo">Демо</option><option value="real">Реальный</option><option value="none">Не указан</option>
        </select>
      </label>
    </div>
    <section id="journal-marks"></section>

    <div class="journal-metrics">
      <div class="journal-card"><div class="journal-card-label">Сделок</div><div class="journal-card-value" id="journal-m-trades">0</div></div>
      <div class="journal-card"><div class="journal-card-label">Win Rate</div><div class="journal-card-value" id="journal-m-winrate">0%</div></div>
      <div class="journal-card"><div class="journal-card-label">Profit Factor</div><div class="journal-card-value" id="journal-m-pf">0</div></div>
      <div class="journal-card"><div class="journal-card-label">Чистый P&L</div><div class="journal-card-value" id="journal-m-pnl">$0</div></div>
      <div class="journal-card"><div class="journal-card-label">Итого R</div><div class="journal-card-value" id="journal-m-r">0R</div></div>
      <div class="journal-card"><div class="journal-card-label">Макс. просадка</div><div class="journal-card-value" id="journal-m-dd">$0</div></div>
      <div class="journal-card"><div class="journal-card-label">По правилам</div><div class="journal-card-value" id="journal-m-discipline">0%</div></div>
      <div class="journal-card"><div class="journal-card-label">Показано</div><div class="journal-card-value" id="journal-m-filtered">0 / 0</div></div>
    </div>

    <div class="journal-empty" id="journal-empty" style="display:none"></div>
    <div class="journal-toolbar">
      <button class="journal-button secondary" id="journal-export-csv" type="button">Экспорт сводки CSV</button>
      <button class="journal-button secondary" id="journal-export-html" type="button">Экспорт отчёта HTML</button>
    </div>
    <section class="journal-insights">
      <h3>Автоматические выводы</h3>
      <ul id="journal-insights-list"></ul>
    </section>
    <section class="journal-heatmap-wrap">
      <h3>Результат по дням и часам</h3>
      <p>Цвет показывает итог в R, число — количество сделок.</p>
      <div class="journal-heatmap-scroll"><div class="journal-heatmap" id="journal-heatmap"></div></div>
    </section>
    <div class="journal-chart-wrap"><h3>Equity curve</h3><canvas id="journal-equity"></canvas></div>
    <div class="journal-rules">
      <h3>Сделки по правилам и с нарушениями</h3>
      <div class="journal-rules-grid">
        <div class="journal-rule-card" id="journal-rules-yes"></div>
        <div class="journal-rule-card" id="journal-rules-no"></div>
      </div>
    </div>
    <div id="account-compare"></div>
    <div class="journal-breakdowns">
      <div class="journal-breakdown"><h3>По парам</h3><div class="journal-table-scroll"><table class="journal-table compact"><thead><tr><th>Группа</th><th>Сделки</th><th>WR</th><th>P&L</th><th>R</th></tr></thead><tbody id="journal-by-pair"></tbody></table></div></div>
      <div class="journal-breakdown"><h3>По сетапам</h3><div class="journal-table-scroll"><table class="journal-table compact"><thead><tr><th>Группа</th><th>Сделки</th><th>WR</th><th>P&L</th><th>R</th></tr></thead><tbody id="journal-by-setup"></tbody></table></div></div>
      <div class="journal-breakdown"><h3>По направлениям</h3><div class="journal-table-scroll"><table class="journal-table compact"><thead><tr><th>Группа</th><th>Сделки</th><th>WR</th><th>P&L</th><th>R</th></tr></thead><tbody id="journal-by-direction"></tbody></table></div></div>
      <div class="journal-breakdown"><h3>По эмоциям</h3><div class="journal-table-scroll"><table class="journal-table compact"><thead><tr><th>Группа</th><th>Сделки</th><th>WR</th><th>P&L</th><th>R</th></tr></thead><tbody id="journal-by-emotion"></tbody></table></div></div>
    </div>
    <div class="journal-table-wrap">
      <h3>Последние 30 сделок</h3>
      <div class="journal-table-scroll">
        <table class="journal-table">
          <thead><tr><th>Дата</th><th>Время</th><th>Пара</th><th>Dir</th><th>Сетап</th><th>Исход</th><th>P&L</th><th>R</th></tr></thead>
          <tbody id="journal-table-body"></tbody>
        </table>
      </div>
    </div>
  </div>
</div>

<script id="journal-demo-data" type="text/plain">
id,date,time,pair,direction,setup,risk_usd,result_usd,result_r,outcome,followed_rules,emotions
1,2026-05-11,09:15,EURUSD,long,EMA50 pullback,10,20,2,win,yes,calm
2,2026-05-12,14:30,GBPUSD,short,Resistance rejection,10,-10,-1,loss,yes,calm
3,2026-05-13,16:10,EURUSD,long,Breakout,10,-10,-1,loss,no,frustrated
4,2026-05-14,10:40,USDJPY,short,London range,10,15,1.5,win,yes,calm
5,2026-05-15,18:20,GBPUSD,long,FOMO entry,10,-12,-1.2,loss,no,anxious
6,2026-05-18,11:05,EURUSD,long,EMA50 pullback,10,20,2,win,yes,calm
</script>

## Как читать результаты

- **Win Rate** считается только по Win/Loss; безубыток не искажает процент.
- **Profit Factor** = сумма прибылей / сумма убытков.
- **Итого R** берётся из `result_r`; если поля нет, считается как `result_usd / risk_usd`.
- **Максимальная просадка** — самое глубокое падение equity от предыдущего пика.
- **По правилам** — доля `yes` среди сделок, где это поле заполнено.

Для надёжных выводов накопи хотя бы **30 сделок одной стратегии**.

## Записать сделку вручную

Торгуешь с телефона или отчёта нет под рукой — открой «Записать сделку вручную»
под загрузкой файла. Хватит четырёх полей: пара, направление, дата и результат.
Результат впиши в долларах, в R или сразу в обоих.

- **Только R.** Сделка войдёт в средний R, но не в сумму и не в годовой итог:
  денег журнал не придумывает.
- **Только доллары.** Наоборот: в сумме сделка есть, а в среднем R её нет,
  потому что риск неизвестен.
- **Ошибся.** Удали запись в списке под формой и впиши заново.

!!! warning "Не посчитай одну сделку дважды"
    Если позже загрузишь отчёт MT5 с теми же сделками, удали их ручные записи.
    Сам журнал их не склеивает.

## Отметить правила и эмоции

MT5 не знает, торговал ли ты по плану и что чувствовал. После импорта эти поля
пустые, а без них не посчитать ни дисциплину, ни дорогие привычки. Блок
«Отметить правила и эмоции» показывает сделки по одной, от новых к старым.
Отметил правила и эмоцию — открылась следующая. Второе касание той же кнопки
снимает отметку.

Отметки сохраняются сразу, и повторный отчёт MT5 их не стирает: новые сделки
допишутся, прежние журнал узнает по номеру. CSV работает иначе: он заменяет
прежний импорт того же счёта. Если при этом пропадут отмеченные сделки, журнал
сначала спросит.

!!! tip "Отмечай в тот же день"
    Через неделю результат сделки ты вспомнишь, а что чувствовал на входе — уже
    вряд ли.

## Демо и реальный счёт в одном журнале

При импорте выбери, с какого счёта файл. Можно отметить счёт и позже, в том
числе у всех показанных сделок сразу. Файл с одного счёта не затирает сделки
другого. В своём CSV счёт задаёт колонка `account` со значением `demo` или `real`.

Фильтр «Счёт» показывает счета по отдельности, а таблица «Демо и реальный счёт
рядом» сравнивает их. Старые сделки без отметки никуда не денутся, но в сравнение
не войдут: угадывать счёт за тебя журнал не станет. Сделки с отметкой «демо» не
входят в годовой итог для декларации.

В отчёте MT5 нет риска на сделку, поэтому средний R по таким сделкам неизвестен:
в таблице будет прочерк. Нужен R — веди CSV с колонкой `risk_usd`.

Что делать, если на реальном счёте выходит хуже, — в разборе
[«Демо и реальный счёт»](README.md#demo-real).

## Отчёт за неделю и за месяц

Отчёт открывается на последней неделе. Кнопка «Месяц» переключает его на месяцы,
а прошлый период можно выбрать в списке. Фильтры журнала действуют и здесь: так
можно посмотреть месяц только по реальному счёту.

- **Убытков подряд, максимум** — самая длинная серия убытков за период. Безубыток
  её не прерывает.
- **По правилам** — доля сделок по плану среди тех, где ты это отметил.
- **Изменение** — разница с предыдущим периодом в R.

В месячном отчёте есть кривая: накопленный результат на конец каждого месяца.
Один месяц почти ничего не доказывает, поэтому смотри на направление за несколько
месяцев. Если риск известен не у всех сделок, кривая считается в долларах.

## Сколько сберегли бы твои стоп-правила

Блок проходит твою историю заново, как будто ты останавливался после нескольких
убытков подряд или на дневном лимите в R. Сделки, открытые после стопа, он
пропускает до конца дня и показывает обе стороны: сколько убытка это сберегло бы
и сколько прибыли отрезало бы.

Как он считает:

- серия убытков переходит на следующий день: два убытка вчера и один сегодня — это
  три подряд. После сработавшего стопа счёт серии завтра начинается заново;
- сделку, открытую до стопа, правило не отменяет;
- если времени в записи нет, сделки одного дня идут в том порядке, в каком записаны;
- если риск неизвестен, как в отчёте MT5, дневной лимит в R такую сделку не видит.
  Для неё работает только счёт убытков подряд.

!!! warning "Это не прогноз"
    Прошлое не обещает будущего. Если правило отрезало бы тебе прибыль, это ещё не
    повод его убрать: оно нужно, чтобы один плохой день не съел счёт. Не подбирай
    число под свою историю: правило, которое лучше всех подошло к прошлым сделкам,
    на новых часто работает хуже.

Лимиты подставляются с экрана [«Перед сделкой»](../tools/trade-desk.md). Если ты их
не задавал, стоят 3 убытка подряд и 2R за день.

## Лаборатория стратегии и тренировки

Версия стратегии сохраняется вместе с планом сделки. Изменение правил создаёт
новую версию, поэтому статистика разных экспериментов не смешивается. После
целевого числа сделок лаборатория показывает expectancy, дисциплину, просадку и
общий результат в R.

Ошибки из закрытых сделок автоматически формируют локальную очередь тренировок:
перенос стопа, FOMO и нарушение правил превращаются в задания Replay по 10
упражнений. Данные очереди не покидают браузер.
