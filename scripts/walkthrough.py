"""Demo walkthrough: 12 steps of a real agent run (7 December 2026, revised 31 December).

RU demo page — the Russian run "Удержание подписки домашних тренировок" (assets/docs/fitness);
EN demo page — the English run "Trial-to-paid decline in invoicing SaaS" (assets/docs/invoicing).
Every number comes from the run files (claims.jsonl, sources.jsonl, 03_options.md, decisions.jsonl,
07_quality_review.md); each step links to its file in assets/docs/<run>/steps/.

The built demo pages get the walkthrough instead of the old one; the landing gets a teaser.
CSS/JS have no Cyrillic.
"""
from __future__ import annotations

import re
from pathlib import Path

MARK = ("<!--walk:start-->", "<!--walk:end-->")
MARK_CSS = ("/*walk:start*/", "/*walk:end*/")
MARK_LAND = ("<!--demo:start-->", "<!--demo:end-->")

RUN = {
    "ru": {
        "dir": "fitness",
        "title": "Удержание подписки домашних тренировок",
        "page_title": "Демо-разбор: «Удержание подписки домашних тренировок» — реальный прогон агента",
        "page_desc": "Пошаговый разбор прогона агента: 16 источников, 60 действующих утверждений, "
                     "6 вариантов, решение и six-pager Gate 1 на русском и английском.",
        "label": "Пошаговый разбор прогона",
        "h2": '«Удержание подписки домашних тренировок»: <span class="acc">все 12 шагов</span>',
        "lead": "Прогон 7 декабря 2026 года в Claude Code занял около 25 минут. 31 декабря документы перепроверили и "
                "исправили, числа ниже — из новой версии. Паузы на бриф, выбор и решение пройдены в режиме "
                "автопрогона: агент брал свой рекомендованный вариант и записывал это в журнал. Живой руководитель "
                "решение не утверждал.",
        "file": "Файл шага",
        "kinds_t": "Реестр утверждений",
        "kinds": [("факты", 28, "#5FBF77"), ("выводы", 9, "#EE8A3C"), ("допущения", 9, "#8C877F"),
                  ("гипотезы", 7, "#E8B34B"), ("прогнозы", 7, "#C98BE0")],
        "kinds_note": "60 действующих записей. Ещё 21 заменена более точной формулировкой и осталась в истории.",
        "opts_t": "Взвешенная оценка вариантов",
        "opts": [("A", "Оставить как есть", 2.40), ("B", "Сначала диагностика и быстрые шаги", 3.55),
                 ("C", "«Первые 6 недель» — продукт привычки", 3.70), ("D", "Первый платный период под срок привычки", 2.90),
                 ("E", "Сменить привлечение и обещание", 3.05), ("F", "Свернуть подписку или закрыть направление", 1.00)],
        "opts_max": 5, "pick": ["B", "C"],
        "steps": [
            ("Бриф", "intake", "00_brief.md",
             "Размытый запрос превращён в проверяемый вопрос: почему за полгода падает доля продлений после "
             "первого платного месяца и какие изменения продукта и коммуникации её вернут. Критерий успеха — рост "
             "продлений без падения выручки на платящего; контрметрики — возвраты, жалобы, отмены в первые 7 дней.",
             "Пауза: человек подтверждает бриф"),
            ("Источники", "sources", None,
             "16 открытых источников: отчёты о подписочных приложениях 2025 и 2026 годов, исследования оттока и "
             "ошибок оплаты, правила Google Play и App Store, научные работы о формировании привычки. "
             "Каждый получил карточку, дату и SHA-256.", None),
            ("Исследование", "research", "01_research_plan.md",
             "План от вопросов, которые могут изменить решение. Из источников — утверждения с типом и силой "
             "доказательства. Догадки не записываются как факты, у каждого допущения указано, откуда оно взялось.", None),
            ("Сегменты", "discovery", "02_situation.md",
             "Три сегмента и их задачи: новички с импульсной мотивацией, возвращающиеся к тренировкам и регулярные "
             "практики. Размеры честно помечены как пробел — внутренних данных нет.", None),
            ("Картина ситуации", "situation", "02_situation.md",
             "Главный вывод неудобный: причина падения за полгода внешними данными не объясняется. Постоянные "
             "факторы известны — рынок теряет 39–58% на первом продлении, привычка складывается в среднем 66 дней, "
             "а по обзору 20 исследований — от двух до пяти месяцев. Пять пробелов с ценой и сроком их закрытия.", None),
            ("Варианты и red team", "options", "03_options.md",
             "Шесть содержательно разных вариантов, включая «оставить как есть» и «закрыть». Red team нашёл 7 "
             "возражений, и каждое изменило варианты: например, прогноз «+3–8 п.п.» без опоры убран, добавлена "
             "чувствительность — победителя между C и E определит диагностика, а не таблица.", None),
            ("Выбор", "choice", "03_options.md",
             "Рекомендация поэтапная: сейчас — B (диагностика, платёжная механика, опрос при отмене, сводка перед "
             "списанием), на комитете — C «Первые 6 недель», если подтвердится падение активации. Названы условия, "
             "при которых выбор меняется на E или D.", "Пауза: человек выбирает вариант"),
            ("Стратегия", "strategy", "04_product_strategy.md",
             "Продуктовая стратегия с дорожной картой, экономикой и осознанными отказами; коммуникационная — с "
             "одной фразой: «Привычка тренироваться складывается не за месяц — первые недели мы пройдём вместе». "
             "Каждое обещание сверено с продуктом.", None),
            ("План проверки", "validation", "06_validation_plan.md",
             "Пять гипотез, у каждой — ожидаемое изменение, база сравнения, срок, контрметрики и критерий решения: "
             "от диагностики когорт до программы «Первые 6 недель».", None),
            ("Ревью качества", "review", "07_quality_review.md",
             "Автопроверка: 98 из 100, ошибок 0, одно предупреждение с объяснением. Оценка по 120 критериям: выполнено 118, "
             "ещё два требуют данных и людей заказчика. В файле ревью перечислено, что было неверно в первой версии.", None),
            ("Решение", "decision", None,
             "Решение записано как предложенное и ждёт утверждения. Метрика — продление после первого месяца, цель +3,3 п.п. к "
             "контролю в A/B к 30.09.2027. Пересмотр 04.02.2027, четыре обязательства с ответственными и сроками.",
             "Пауза: человек утверждает решение"),
            ("Финальный пакет", "finish", None,
             "Одна команда pfs finish собрала six-pager Gate 1 на русском и английском (MD, DOCX, PDF), полный "
             "отчёт, Excel-модели, роудмап и презентацию. Мониторинг обязательств — только по команде.", None),
        ],
        "sources": ["revenuecat.com ×7", "recurly.com ×2", "pmc.ncbi.nlm.nih.gov ×2", "developer.android.com",
                    "developer.apple.com", "bps.org.uk", "scientificamerican.com", "techradar.com"],
        "commit_t": "Обязательства решения",
        "commits": [("K1", "Выгрузки биллинга и аналитики, когорты продлений", "Продуктовый аналитик", "22.01.2027"),
                    ("K2", "Льготный период в Google Play и App Store, сообщение о проблеме оплаты", "Владелец платежей", "22.01.2027"),
                    ("K3", "10–12 интервью с ушедшими", "UX-исследователь", "29.01.2027"),
                    ("K4", "Старт A/B сводки перед списанием", "Продакт-менеджер подписки", "01.02.2027")],
        "pkg_t": "Что получил комитет",
        "pkg": [("Six-pager Gate 1 (RU)", "SIX_PAGER.pdf"), ("Six-pager Gate 1 (EN)", "SIX_PAGER_EN.pdf"),
                ("Полный отчёт", "REPORT.docx"), ("Юнит-экономика", "unit_economics.xlsx"),
                ("Когорты", "cohort_retention.xlsx"), ("Роудмап", "roadmap.xlsx"), ("Презентация", "deck.html")],
        "human": "человек",
        "teaser": {
            "label": "Демо-прогон", "h2": '«Удержание подписки домашних тренировок»: <span class="acc">от запроса до решения</span>',
            "p": "Запрос руководителя дословно: «За последние полгода всё меньше пользователей продлевают подписку после "
                 "первого месяца. Нужно понять, что происходит, что менять в продукте и что сказать пользователям». "
                 "Компания условная, источники настоящие. Числа — из файлов проекта, версия от 31 декабря.",
            "btn": "Открыть разбор",
            "stats": [("16", "источников"), ("60", "утверждений, из них факты — 28"), ("A–F", "шесть вариантов, включая «закрыть»"),
                      ("7", "возражений red team изменили варианты"), ("B → C", "выбор: диагностика, затем «Первые 6 недель»"),
                      ("98/100", "автопроверка, ошибок 0")],
        },
    },
    "en": {
        "dir": "invoicing",
        "title": "Trial-to-paid decline in invoicing SaaS",
        "page_title": "Demo walkthrough: Trial-to-paid decline in invoicing SaaS — a real agent run",
        "page_desc": "A step-by-step walkthrough of an agent run: 17 sources, 49 active claims, "
                     "6 options, a decision and a Gate 1 six-pager in English.",
        "label": "Step-by-step walkthrough",
        "h2": 'Trial-to-paid decline in invoicing SaaS: <span class="acc">all 12 steps</span>',
        "lead": "The run of 7 December 2026 in Claude Code took about 19 minutes, entirely in English. On 31 December the "
                "documents were rechecked and corrected, and the numbers below come from the new version. The brief, choice "
                "and decision pauses ran in autopilot mode: the agent took its own recommended option and logged it. No "
                "real product lead has approved the decision.",
        "file": "Step file",
        "kinds_t": "Claim register",
        "kinds": [("facts", 16, "#5FBF77"), ("assumptions", 11, "#8C877F"), ("inferences", 9, "#EE8A3C"),
                  ("forecasts", 8, "#C98BE0"), ("hypotheses", 5, "#E8B34B")],
        "kinds_note": "49 active records. Another 23 were replaced by more precise wording and stay in the history.",
        "opts_t": "Weighted option scores",
        "opts": [("A", "Keep as is", 2.8), ("B", "Agency billing-cycle trial and positioning", 3.3),
                 ("C", "Reverse trial with a limited free tier", 2.3), ("D", "Card-required (opt-out) trial", 3.1),
                 ("E", "Qualify acquisition (fix the mix)", 3.1), ("F", "Wind down the direction", 1.6)],
        "opts_max": 5, "pick": ["B"],
        "steps": [
            ("Brief", "intake", "00_brief.md",
             "A vague request became a testable question: has trial-to-paid fallen because of who signs up (mix), "
             "what they experience in the trial (activation) or how the price compares (value), and what should "
             "change in product, pricing and messaging.", "Pause: a person confirms the brief"),
            ("Sources", "sources", None,
             "17 open sources: trial conversion benchmarks, competitor price pages and price-change notes, "
             "European e-invoicing mandates, agency invoicing guides and US Census data on small firms. Each got a "
             "card, a date and a SHA-256 hash.", None),
            ("Research", "research", "01_research_plan.md",
             "A plan built from the questions that could change the decision. Every claim has a kind and an evidence "
             "grade. Guesses are never stored as facts, and each assumption says where it came from.", None),
            ("Segments", "discovery", "02_situation.md",
             "Small creative agencies of about 2–25 people are the core segment; solo freelancers are treated as a "
             "mix effect; EU agencies under e-invoicing mandates are an emerging segment.", None),
            ("Situation", "situation", "02_situation.md",
             "Open sources do not support “we became too expensive”: incumbents raised prices in 2025–2026. "
             "Free tools now cover basic invoicing, and specialists sell the agency billing job. The US niche is about 48,000 small firms. Six named gaps, "
             "with the cost of closing each.", None),
            ("Options and red team", "options", "03_options.md",
             "Six genuinely different options, including keeping things as they are and winding down. The red team "
             "raised objections that changed the options: a 14-day trial existed last year too, so a diagnostic "
             "gate was added, and success is measured as paid accounts per visitor, not the trial rate.", None),
            ("Choice", "choice", "03_options.md",
             "Option B behind a two-week diagnostic gate that also decides between B and E. The recommendation "
             "names the findings that would switch it to E, C or D.", "Pause: a person picks the option"),
            ("Strategy", "strategy", "04_product_strategy.md",
             "Product strategy with a roadmap, economics and conscious trade-offs; communication strategy with one "
             "line: “Send every retainer and milestone invoice on time, with reminders handled, without leaving your "
             "accounting software.”", None),
            ("Validation plan", "validation", "06_validation_plan.md",
             "A diagnostic gate and two hypotheses, each with the expected change, baseline, deadline, "
             "counter-metrics and a decision rule, plus 10–15 lost-trial interviews.", None),
            ("Quality review", "review", "07_quality_review.md",
             "Automatic check: 98 of 100, 0 errors, one explained warning. Audit by 120 criteria: 118 met, the other two need "
             "the customer's data and people. The review file lists what was wrong in the first version.", None),
            ("Decision", "decision", None,
             "The decision is recorded as proposed and awaits approval: paid agency accounts per 1,000 trial starts from 80 to "
             "91–102 by 31 December 2027, existing prices unchanged, four commitments with owners and dates.",
             "Pause: a person approves the decision"),
            ("Final package", "finish", None,
             "One command, pfs finish, built the Gate 1 six-pager (MD, DOCX, PDF), the full report, Excel models, "
             "a roadmap and a deck. Monitoring of commitments runs only on request.", None),
        ],
        "sources": ["firstpagesage.com", "userpilot.com", "chartmogul.com", "census.gov", "freshbooks.com ×2", "nerdwallet.com ×2",
                    "xero.com", "fiskaly.com ×2", "toolradar.com", "productive.io", "cxl.com", "elenaverna.com",
                    "lennysnewsletter.com", "lilachbullock.com"],
        "commit_t": "Decision commitments",
        "commits": [("K1", "Diagnostic gate: agency trial volume, cohort split, first-invoice funnel, e-invoicing audit, price check", "Head of Analytics", "29 Jan 2027"),
                    ("K2", "10–15 lost-trial interviews", "Product lead", "5 Feb 2027"),
                    ("K3", "A/B test of the guided first invoice and the 30-day extension", "Product lead, Activation", "1 Mar 2027"),
                    ("K4", "Agency landing pages; cut free-invoice keywords", "Head of Marketing", "15 Mar 2027")],
        "pkg_t": "What the committee got",
        "pkg": [("Gate 1 six-pager", "SIX_PAGER.pdf"), ("Six-pager DOCX", "SIX_PAGER.docx"),
                ("Full report", "REPORT.docx"), ("Unit economics", "unit_economics.xlsx"),
                ("Market sizing", "market_sizing.xlsx"), ("Growth model", "growth_model.xlsx"),
                ("Roadmap", "roadmap.xlsx"), ("Deck", "deck.html")],
        "human": "human",
        "teaser": {
            "label": "Demo run", "h2": 'Trial-to-paid decline in invoicing SaaS: <span class="acc">from request to decision</span>',
            "p": "The product lead's request, verbatim: “A B2B invoicing SaaS for small creative agencies: fewer trial "
                 "accounts convert to paid plans than a year ago. We need to understand why, decide what to change in "
                 "the product and pricing, and what to tell prospects.” The company is illustrative, the sources are "
                 "real, and the numbers come from the project files as of 31 December.",
            "btn": "Open the walkthrough",
            "stats": [("17", "sources"), ("49", "claims, 16 of them facts"), ("A–F", "six options, including wind down"),
                      ("48,125", "small US agencies: the size of the niche"), ("B", "choice: billing-cycle trial behind a gate"),
                      ("98/100", "automatic check, 0 errors")],
        },
    },
}


def _kinds_bar(r: dict) -> str:
    total = sum(n for _, n, _ in r["kinds"])
    segs = "".join(f'<i style="--w:{n / total * 100:.2f}%;background:{c}" title="{k}: {n}"></i>' for k, n, c in r["kinds"])
    leg = "".join(f'<li><i style="background:{c}"></i>{k} <b>{n}</b></li>' for k, n, c in r["kinds"])
    return (f'<div class="wk-viz"><small>{r["kinds_t"]}</small><div class="wk-bar">{segs}</div>'
            f'<ul class="wk-leg">{leg}</ul><p>{r["kinds_note"]}</p></div>')


def _opts_chart(r: dict) -> str:
    rows = []
    for k, name, v in r["opts"]:
        pick = " pick" if k in r["pick"] else ""
        val = f"{v:.2f}".replace(".", ",") if r is RUN["ru"] else f"{v:.1f}"
        rows.append(f'<li class="wk-o{pick}"><span class="k">{k}</span><span class="n">{name}</span>'
                    f'<span class="t"><i style="--w:{v / r["opts_max"] * 100:.1f}%"></i></span><b>{val}</b></li>')
    return f'<div class="wk-viz"><small>{r["opts_t"]}</small><ul class="wk-opts">{"".join(rows)}</ul></div>'


def _sources(r: dict) -> str:
    return '<div class="wk-chips">' + "".join(f"<span>{s}</span>" for s in r["sources"]) + "</div>"


def _commits(r: dict) -> str:
    rows = "".join(f'<li><b>{k}</b><span>{w}</span><em>{o} · {d}</em></li>' for k, w, o, d in r["commits"])
    return f'<div class="wk-viz"><small>{r["commit_t"]}</small><ul class="wk-com">{rows}</ul></div>'


def _pkg(r: dict, base: str) -> str:
    links = "".join(f'<a class="rx-dl{" rx-main" if i == 0 else ""}" href="{base}{f}" target="_blank" rel="noopener">{n}</a>'
                    for i, (n, f) in enumerate(r["pkg"]))
    return f'<div class="wk-viz"><small>{r["pkg_t"]}</small><div class="rx-links">{links}</div></div>'


def walkthrough_html(lang: str) -> str:
    r = RUN[lang]
    a = "" if lang == "ru" else "../"
    base = f"{a}assets/docs/{r['dir']}/"
    items = []
    for i, (name, key, f, text, pause) in enumerate(r["steps"], 1):
        extra = ""
        if key == "sources":
            extra = _sources(r)
        elif key == "research":
            extra = _kinds_bar(r)
        elif key == "options":
            extra = _opts_chart(r)
        elif key == "decision":
            extra = _commits(r)
        elif key == "finish":
            extra = _pkg(r, base)
        link = (f'<a class="wk-file" href="{base}steps/{f}" target="_blank" rel="noopener">{r["file"]}: {f}</a>'
                if f else "")
        p = f'<span class="wk-pause">{pause}</span>' if pause else ""
        hum = " human" if pause else ""
        items.append(f'<li class="wk-step rx-r{hum}"><div class="wk-n"><span>{i:02d}</span></div>'
                     f'<div class="wk-card"><div class="wk-top"><h3>{name}</h3><code>{"pfs finish" if key == "finish" else "pfs step " + key}</code>{p}</div>'
                     f'<p>{text}</p>{extra}{link}</div></li>')
    return (f'{MARK[0]}\n<section id="work" class="rx wk" aria-labelledby="wk-h">\n'
            f'<div class="rx-bg" aria-hidden="true"><span class="o1" data-par="-0.10"></span><span class="o2" data-par="0.07"></span><span class="grid"></span></div>\n'
            f'<div class="wrap rx-wrap">\n<div class="head rx-head rx-r"><div class="label">{r["label"]}</div>'
            f'<h2 id="wk-h">{r["h2"]}</h2><p>{r["lead"]}</p></div>\n'
            f'<ol class="wk-list"><span class="wk-line" aria-hidden="true"><i></i></span>{"".join(items)}</ol>\n'
            f'</div>\n</section>\n{MARK[1]}')


def teaser_html(lang: str) -> str:
    r = RUN[lang]
    t = r["teaser"]
    stats = "".join(f'<div><dt><span>{s}</span></dt><dd style="margin:0"><b>{v}</b></dd></div>' for v, s in t["stats"])
    return (f'{MARK_LAND[0]}\n<section id="demo" aria-labelledby="demo-h">\n  <div class="wrap demo">\n'
            f'    <div class="head" style="margin:0">\n      <div class="label">{t["label"]}</div>\n'
            f'      <h2 id="demo-h">{t["h2"]}</h2>\n      <p>{t["p"]}</p>\n'
            f'      <div><a class="pill pill-b pill-sm" href="demo.html#work" data-goal="cta_demo_click">{t["btn"]}<span class="arr">'
            '<svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M3 8h9M8.5 4.5 12 8l-3.5 3.5" stroke="currentColor" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span></a></div>\n    </div>\n'
            f'    <div>\n      <dl class="stats">{stats}</dl>\n    </div>\n  </div>\n</section>\n{MARK_LAND[1]}')


CSS = r"""
/* demo walkthrough: timeline with a scroll-filled line */
.wk .wk-list{list-style:none;margin:0;padding:0 0 0 0;position:relative;display:flex;flex-direction:column;gap:18px}
.wk-line{position:absolute;left:27px;top:8px;bottom:8px;width:2px;background:rgba(214,210,204,.12);border-radius:2px}
.wk-line i{position:absolute;left:0;top:0;width:100%;height:var(--p,0%);background:linear-gradient(180deg,#EE8A3C,#E8B34B);border-radius:2px;box-shadow:0 0 14px rgba(238,138,60,.6)}
.wk-step{position:relative;display:grid;grid-template-columns:56px minmax(0,1fr);gap:18px;align-items:start}
.wk-n{position:sticky;top:110px;display:flex;justify-content:center}
.wk-n span{display:flex;align-items:center;justify-content:center;width:56px;height:56px;border-radius:50%;background:#151311;border:1px solid rgba(214,210,204,.18);color:#F1EEE9;font-weight:500;font-variant-numeric:tabular-nums;transition:background .4s,border-color .4s,color .4s,box-shadow .4s}
.wk-step.in .wk-n span{border-color:rgba(238,138,60,.7);box-shadow:0 0 0 6px rgba(238,138,60,.10)}
.wk-step.human .wk-n span{background:#EE8A3C;color:#1A0E05;border-color:transparent}
.wk-card{padding:24px 26px;border:1px solid rgba(214,210,204,.14);border-radius:20px;background:linear-gradient(160deg,rgba(26,21,17,.92),rgba(18,16,14,.88));display:flex;flex-direction:column;gap:12px;min-width:0}
.wk-top{display:flex;flex-wrap:wrap;align-items:center;gap:10px}
.wk-top h3{margin:0;font-size:21px;font-weight:500;color:#F1EEE9}
.wk-top code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:12px;color:#8C877F;border:1px solid rgba(214,210,204,.14);border-radius:7px;padding:2px 7px}
.wk-pause{font-size:11px;font-weight:500;letter-spacing:.08em;text-transform:uppercase;color:#1A0E05;background:#EE8A3C;border-radius:999px;padding:4px 10px}
.wk-card>p{margin:0;color:#D6D2CC;font-size:15.5px;line-height:1.6}
.rx .wk-file{align-self:flex-start;font-size:13px;color:#8C877F;text-decoration:none;border-bottom:1px dashed rgba(238,138,60,.5)}
.rx .wk-file:hover{color:#EE8A3C;text-decoration:none}
.wk-viz{display:flex;flex-direction:column;gap:10px;padding:16px 18px;border:1px solid rgba(214,210,204,.10);border-radius:14px;background:rgba(11,10,9,.45)}
.wk-viz small{font-size:11px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:#8C877F}
.wk-viz p{margin:0;font-size:13px;color:#8C877F}
.wk-bar{display:flex;height:14px;border-radius:8px;overflow:hidden;gap:2px}
.wk-bar i{display:block;width:var(--w);height:100%}
.wk-leg{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13px;color:#D6D2CC}
.wk-leg li{display:flex;align-items:center;gap:6px}.wk-leg li i{width:9px;height:9px;border-radius:3px}.wk-leg b{color:#F1EEE9;font-weight:500}
.wk-opts{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
.wk-o{display:grid;grid-template-columns:24px minmax(0,1.3fr) minmax(0,1fr) 44px;gap:12px;align-items:center;font-size:13.5px;color:#8C877F}
.wk-o .k{font-weight:600;color:#D6D2CC}.wk-o .n{min-width:0}
.wk-o .t{height:10px;border-radius:6px;background:rgba(214,210,204,.08);overflow:hidden}
.wk-o .t i{display:block;height:100%;width:var(--w);border-radius:6px;background:rgba(214,210,204,.35)}
.wk-o b{text-align:right;color:#D6D2CC;font-weight:500;font-variant-numeric:tabular-nums}
.wk-o.pick .n,.wk-o.pick b{color:#F1EEE9}.wk-o.pick .k{color:#EE8A3C}
.wk-o.pick .t i{background:linear-gradient(90deg,#EE8A3C,#E8B34B);box-shadow:0 0 12px rgba(238,138,60,.5)}
.wk-chips{display:flex;flex-wrap:wrap;gap:6px}
.wk-chips span{font-size:12.5px;padding:4px 10px;border:1px solid rgba(214,210,204,.14);border-radius:999px;color:#D6D2CC;background:rgba(11,10,9,.4)}
.wk-com{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
.wk-com li{display:grid;grid-template-columns:34px minmax(0,1fr);gap:2px 10px;font-size:14px;color:#D6D2CC}
.wk-com b{grid-row:span 2;color:#EE8A3C;font-weight:600}.wk-com em{font-style:normal;font-size:12.5px;color:#8C877F}
.rx.js .wk-step .wk-bar i,.rx.js .wk-step .wk-o .t i{transform-origin:left;transform:scaleX(0);transition:transform 1.2s cubic-bezier(.2,.7,.2,1) .25s}
.rx.js .wk-step.in .wk-bar i,.rx.js .wk-step.in .wk-o .t i{transform:none}
@media (max-width:640px){
  .wk-step{grid-template-columns:40px minmax(0,1fr);gap:12px}
  .wk-n span{width:40px;height:40px;font-size:14px}
  .wk-line{left:19px}
  .wk-card{padding:18px}
  .wk-o{grid-template-columns:20px minmax(0,1fr) 40px;row-gap:4px}
  .wk-o .t{grid-column:2/4;grid-row:2}
}
@media (prefers-reduced-motion:reduce){.rx.js .wk-step .wk-bar i,.rx.js .wk-step .wk-o .t i{transform:none!important;transition:none!important}}
"""

JS = r"""
<script>
(function(){
  var l=document.querySelector('.wk-list');if(!l)return;var bar=l.querySelector('.wk-line i');
  var RM=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(RM){bar.style.setProperty('--p','100%');return}
  var t=false;function f(){if(t)return;t=true;requestAnimationFrame(function(){
    var b=l.getBoundingClientRect();var p=(innerHeight*0.6-b.top)/b.height;p=Math.max(0,Math.min(1,p));
    bar.style.setProperty('--p',(p*100).toFixed(1)+'%');t=false})}
  addEventListener('scroll',f,{passive:true});f();
})();
</script>
"""

OLD_START = '<div class="rx-div">'


def apply_demo_built(path: Path, lang: str) -> None:
    """Built demo page: drop the old walkthrough (divider ... end of the old content) and put the new one."""
    text = path.read_text(encoding="utf-8")
    r = RUN[lang]
    block = walkthrough_html(lang)
    pat = re.compile(re.escape(MARK[0]) + r".*?" + re.escape(MARK[1]), re.S)
    if pat.search(text):
        text = pat.sub(lambda _m: block, text, count=1)
    else:
        i = text.find(OLD_START)
        j = text.find("<script>\nconst REDUCED")
        if i < 0 or j < 0 or j < i:
            raise RuntimeError(f"{path}: old walkthrough bounds not found")
        text = text[:i] + block + "\n\n" + text[j:]
    text = re.sub(r"<title>.*?</title>", f"<title>{r['page_title']}</title>", text, count=1, flags=re.S)
    text = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{r["page_desc"]}">', text, count=1)
    text = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{r["page_desc"]}">', text, count=1)
    text = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{r["page_title"]}">', text, count=1)
    if MARK_CSS[0] not in text:
        text = text.replace("</style>", MARK_CSS[0] + CSS + MARK_CSS[1] + "\n</style>", 1)
    else:
        text = re.sub(re.escape(MARK_CSS[0]) + r".*?" + re.escape(MARK_CSS[1]), lambda _m: MARK_CSS[0] + CSS + MARK_CSS[1], text, count=1, flags=re.S)
    text = _h1(text, "rep-h")
    if "wk-list" in text and "var l=document.querySelector('.wk-list')" not in text:
        text = text.replace("</main>", JS + "</main>", 1)
    path.write_text(text, encoding="utf-8")


def _h1(text: str, hid: str) -> str:
    """The first block of the page becomes its h1 (the old hero with h1 is gone)."""
    return re.sub(rf'<h2 id="{hid}">(.*?)</h2>', rf'<h1 id="{hid}" class="rx-h1">\1</h1>', text, count=1, flags=re.S)


DEMO_RE = re.compile(r'<section id="demo" aria-labelledby="demo-h">.*?</section>', re.S)


def apply_landing_teaser(path: Path, lang: str) -> None:
    text = path.read_text(encoding="utf-8")
    block = teaser_html(lang)
    pat = re.compile(re.escape(MARK_LAND[0]) + r".*?" + re.escape(MARK_LAND[1]), re.S)
    if pat.search(text):
        text = pat.sub(lambda _m: block, text, count=1)
    else:
        if not DEMO_RE.search(text):
            raise RuntimeError(f"{path}: no #demo section")
        text = DEMO_RE.sub(lambda _m: block, text, count=1)
    path.write_text(text, encoding="utf-8")


MARK_PROOF = ("<!--proof:start-->", "<!--proof:end-->")
PROOF_RE = re.compile(r'<section id="proof" aria-labelledby="proof-h">.*?</section>', re.S)

PROOF = {
    "ru": {
        "label": "Цепочка доказательств",
        "h2": 'Фрагменты реальной работы <span class="acc">демо-прогона «Удержание подписки»</span>',
        "p": "Идентификаторы, числа и формулировки взяты из claims.jsonl и 03_options.md. Сессия сокращена и показывает "
             "итог после доработки 31 декабря.",
        "aria": "Сокращённая сессия демо-прогона",
        "term": [
            ('p', '$', 'pfs new "Удержание подписки домашних тренировок" "Сервис домашних тренировок по подписке: за последние полгода всё меньше пользователей продлевают подписку после первого месяца…"'),
            ('a', 'Шаг 1/12 · intake', ' · бриф подтверждён (автопрогон) · дальше: sources'),
            ('a', 'Шаг 2/12 · sources', ' · 16 источников · 0 запрещённых доменов'),
            ('p', '$', 'pfs claim add "На первом продлении месячные подписки теряют 39–58% подписчиков" --kind fact --source S002 --grade B --quote "monthly drops 39–58%"'),
            ('hi', 'C006 · факт · сила B · цитата сохранена', ''),
            ('p', '$', 'pfs claim supersede "…доля продлений не восстановится сама (прогноз на гипотезе)" --id C041 --reason "red team"'),
            ('hi', 'C051 замещает C041 · история сохранена', ''),
            ('a', 'Шаг 10/12 · review', ' · 98/100 · ошибок 0'),
            ('p', '$', 'pfs finish'),
            ('a', 'готово', ' · six-pager RU и EN · REPORT · Excel · презентация'),
        ],
        "tags": ["C006 · факт", "сила B", "источник S002"],
        "claim": "На первом продлении месячные подписки теряют 39–58% подписчиков",
        "chain": [("C006", "факт · сила B"), ("S002", "отчёт о первом продлении · 2026-12-07"),
                  ("C026", "вывод: списание раньше привычки"), (None, "six-pager · FAQ 1")],
        "xl_t": "03_options · взвешенная оценка",
        "xl": [("A · Оставить как есть", "2,40"), ("B · Диагностика и быстрые шаги", "3,55"),
               ("C · «Первые 6 недель»", "3,70"), ("D · Первый период под срок привычки", "2,90"),
               ("E · Сменить привлечение", "3,05"), ("F · Закрыть направление", "1,00")],
        "xl_note": "Если активация по когортам стабильна, C падает до 3,35 и первым становится B — чувствительность в документе.",
    },
    "en": {
        "label": "Evidence chain",
        "h2": 'Fragments of the real <span class="acc">trial-to-paid demo run</span>',
        "p": "Ids, numbers and wording come from claims.jsonl and 03_options.md. The session is shortened and shows the "
             "result after the revision of 31 December.",
        "aria": "Shortened session of the demo run",
        "term": [
            ('p', '$', 'pfs new --lang en "Trial-to-paid decline in invoicing SaaS" "A B2B invoicing SaaS for small creative agencies: fewer trial accounts convert to paid plans than a year ago…"'),
            ('a', 'Step 1/12 · intake', ' · brief confirmed (autopilot) · next: sources'),
            ('a', 'Step 2/12 · sources', ' · 17 sources · 0 denied domains'),
            ('p', '$', 'pfs claim add "The most common trial length is 14 days (62% of products)" --kind fact --source S003 --grade B'),
            ('hi', 'C006 · fact · grade B · quote stored', ''),
            ('p', '$', 'pfs claim supersede "…extend to 30 days once the first real invoice is sent" --id C048 --reason "dates corrected"'),
            ('hi', 'C071 supersedes C048 · history kept', ''),
            ('a', 'Step 10/12 · review', ' · 98/100 · 0 errors'),
            ('p', '$', 'pfs finish'),
            ('a', 'done', ' · six-pager · REPORT · Excel · deck'),
        ],
        "tags": ["C006 · fact", "grade B", "source S003"],
        "claim": "The most common trial length is 14 days (62% of products), followed by 7 and 30 days (14% each)",
        "chain": [("C006", "fact · grade B"), ("S003", "SaaS conversion report · 2026-12-07"),
                  ("C071", "forecast: 14 → 30-day trial"), (None, "six-pager · Press Release")],
        "xl_t": "03_options · weighted score",
        "xl": [("A · Keep as is", "2.8"), ("B · Agency billing-cycle trial", "3.3"),
               ("C · Reverse trial, free tier", "2.3"), ("D · Card-required trial", "3.1"), ("E · Qualify acquisition", "3.1"),
               ("F · Wind down", "1.6")],
        "xl_note": "Scores are labelled as judgement, not calculation; the diagnostic gate decides between B and E.",
    },
}


def proof_html(lang: str) -> str:
    d = PROOF[lang]
    lines = []
    for kind, a, b in d["term"]:
        if kind == "p":
            lines.append(f'<span class="p">{a}</span> {b}')
        elif kind == "a":
            lines.append(f'<span class="a">{a}</span>{b}')
        else:
            lines.append(f'<span class="hi">{a}</span>')
    tags = "".join(f'<span class="tag{" a" if i == 0 else ""}">{t}</span>' for i, t in enumerate(d["tags"]))
    chain = '<span aria-hidden="true" class="muted">→</span>'.join(
        (f'<span class="chip{" a" if i == 0 else ""}"><em>{k}</em> · {v}</span>' if k else f'<span class="chip">{v}</span>')
        for i, (k, v) in enumerate(d["chain"]))
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in d["xl"])
    return (f'{MARK_PROOF[0]}\n<section id="proof" aria-labelledby="proof-h">\n  <div class="wrap">\n    <div class="head">\n'
            f'      <div class="label">{d["label"]}</div>\n      <h2 id="proof-h">{d["h2"]}</h2>\n      <p>{d["p"]}</p>\n    </div>\n'
            f'    <div class="proof">\n      <div class="term" aria-label="{d["aria"]}">\n'
            f'        <div class="bar" aria-hidden="true"><i></i><i></i><i></i></div>\n        <pre>' + "\n".join(lines) + '</pre>\n      </div>\n'
            f'      <div class="proof-side">\n        <div class="claim">\n          <div class="tags">{tags}</div>\n'
            f'          <p>{d["claim"]}</p>\n          <div class="chain">{chain}</div>\n        </div>\n'
            f'        <div class="xl">\n          <div class="label" style="margin-bottom:10px">{d["xl_t"]}</div>\n'
            f'          <table>{rows}</table>\n          <p class="muted" style="margin:10px 0 0;font-size:13px">{d["xl_note"]}</p>\n'
            f'        </div>\n      </div>\n    </div>\n  </div>\n</section>\n{MARK_PROOF[1]}')


def apply_landing_proof(path: Path, lang: str) -> None:
    text = path.read_text(encoding="utf-8")
    block = proof_html(lang)
    pat = re.compile(re.escape(MARK_PROOF[0]) + r".*?" + re.escape(MARK_PROOF[1]), re.S)
    if pat.search(text):
        text = pat.sub(lambda _m: block, text, count=1)
    elif PROOF_RE.search(text):
        text = PROOF_RE.sub(lambda _m: block, text, count=1)
    else:
        raise RuntimeError(f"{path}: no #proof section")
    path.write_text(text, encoding="utf-8")


# ---- materials page: all files of the demo runs ----

MAT = {
    "ru": {
        "title": "Материалы демо-прогонов — Стратег Фабрики продуктов",
        "desc": "Все файлы прогонов агента: six-pager Gate 1 (PDF, DOCX, MD), полный отчёт, "
                "Excel-модели, роудмап, презентация, файлы каждого шага и реестры утверждений и источников.",
        "label": "Все файлы", "h2": 'Файлы демо-прогонов <span class="acc">целиком</span>',
        "p": "Прогоны 7 декабря, доработанные 31 декабря: документ комитета, полный отчёт, Excel, файлы шагов 00–08 и реестры "
             "в формате JSON Lines. Реестры открываются в любом редакторе: одна строка — одно утверждение или источник.",
        "groups": ["Документ комитета", "Отчёт и презентация", "Excel", "Шаги 00–08", "Реестры"],
        "runs": [("fitness", "Удержание подписки домашних тренировок", "прогон на русском",
                  [("Six-pager PDF", "SIX_PAGER.pdf"), ("DOCX", "SIX_PAGER.docx"), ("MD", "SIX_PAGER.md"),
                   ("Six-pager EN · PDF", "SIX_PAGER_EN.pdf"), ("EN · DOCX", "SIX_PAGER_EN.docx"), ("EN · MD", "SIX_PAGER_EN.md")],
                  [("Полный отчёт DOCX", "REPORT.docx"), ("REPORT.md", "REPORT.md"), ("Презентация", "deck.html")],
                  [("Юнит-экономика", "unit_economics.xlsx"), ("Когорты", "cohort_retention.xlsx"), ("Роудмап", "roadmap.xlsx")]),
                 ("invoicing", "Trial-to-paid decline in invoicing SaaS", "прогон на английском",
                  [("Six-pager PDF", "SIX_PAGER.pdf"), ("DOCX", "SIX_PAGER.docx"), ("MD", "SIX_PAGER.md")],
                  [("Полный отчёт DOCX", "REPORT.docx"), ("REPORT.md", "REPORT.md"), ("Презентация", "deck.html")],
                  [("Юнит-экономика", "unit_economics.xlsx"), ("Рынок", "market_sizing.xlsx"), ("Рост", "growth_model.xlsx"),
                   ("Когорты", "cohort_retention.xlsx"), ("Роудмап", "roadmap.xlsx")])],
        "steps": [("00 бриф", "00_brief.md"), ("01 план", "01_research_plan.md"), ("02 ситуация", "02_situation.md"),
                  ("03 варианты", "03_options.md"), ("04 продукт", "04_product_strategy.md"), ("05 коммуникация", "05_comms_strategy.md"),
                  ("06 проверка", "06_validation_plan.md"), ("07 ревью", "07_quality_review.md"), ("08 оценка", "08_audit.md")],
        "regs": [("утверждения", "claims.jsonl"), ("источники", "sources.jsonl"), ("решения", "decisions.jsonl")],
        "memo_h": 'Пустой шаблон <span class="acc">6 Pager Gate 1</span>',
        "memo_p": "Каркас, который агент собирает командой <code>pfs export --six-pager</code>: шапка, Executive Summary, "
                  "Press Release, FAQ 1–6 с таблицами шаблона и подсказкой в каждом слоте. Текст по слотам потом пишет "
                  "субагент six-pager-writer.",
        "memo_links": [("Скачать DOCX", "school/SIX_PAGER_TEMPLATE.docx"), ("Markdown", "school/SIX_PAGER_TEMPLATE.md")],
        "excel_note": "Excel-книги считаются живыми формулами: поменяйте вход на листе «Ввод» — пересчитается всё. "
                      "Значения с пометкой «ПРИМЕР» — заглушки, их заменяют данными финансов.",
    },
    "en": {
        "title": "Demo run materials — Product Factory Strategist",
        "desc": "Every file of the agent runs: the Gate 1 six-pager (PDF, DOCX, MD), the full report, "
                "Excel models, a roadmap, a deck, the file of each step and the claim and source registers.",
        "label": "All files", "h2": 'Demo run files, <span class="acc">in full</span>',
        "p": "Runs of 7 December, revised on 31 December: the committee document, the full report, Excel, step files 00–08 and the "
             "registers in JSON Lines. The registers open in any editor: one line is one claim or source.",
        "groups": ["Committee document", "Report and deck", "Excel", "Steps 00–08", "Registers"],
        "runs": [("invoicing", "Trial-to-paid decline in invoicing SaaS", "English run",
                  [("Six-pager PDF", "SIX_PAGER.pdf"), ("DOCX", "SIX_PAGER.docx"), ("MD", "SIX_PAGER.md")],
                  [("Full report DOCX", "REPORT.docx"), ("REPORT.md", "REPORT.md"), ("Deck", "deck.html")],
                  [("Unit economics", "unit_economics.xlsx"), ("Market", "market_sizing.xlsx"), ("Growth", "growth_model.xlsx"),
                   ("Cohorts", "cohort_retention.xlsx"), ("Roadmap", "roadmap.xlsx")]),
                 ("fitness", "Home-workout subscription retention", "Russian run",
                  [("Six-pager EN · PDF", "SIX_PAGER_EN.pdf"), ("EN · DOCX", "SIX_PAGER_EN.docx"), ("EN · MD", "SIX_PAGER_EN.md"),
                   ("Russian PDF", "SIX_PAGER.pdf"), ("Russian DOCX", "SIX_PAGER.docx")],
                  [("Full report DOCX", "REPORT.docx"), ("REPORT.md", "REPORT.md"), ("Deck", "deck.html")],
                  [("Unit economics", "unit_economics.xlsx"), ("Cohorts", "cohort_retention.xlsx"), ("Roadmap", "roadmap.xlsx")])],
        "steps": [("00 brief", "00_brief.md"), ("01 plan", "01_research_plan.md"), ("02 situation", "02_situation.md"),
                  ("03 options", "03_options.md"), ("04 product", "04_product_strategy.md"), ("05 comms", "05_comms_strategy.md"),
                  ("06 validation", "06_validation_plan.md"), ("07 review", "07_quality_review.md"), ("08 audit", "08_audit.md")],
        "regs": [("claims", "claims.jsonl"), ("sources", "sources.jsonl"), ("decisions", "decisions.jsonl")],
        "memo_h": 'Blank <span class="acc">Gate 1 6 Pager</span> template',
        "memo_p": "The skeleton the agent builds with <code>pfs export --six-pager</code>: the header, Executive Summary, "
                  "Press Release, FAQ 1–6 with template tables and a hint in every slot. The six-pager-writer subagent "
                  "then writes the text slot by slot.",
        "memo_links": [("Download DOCX", "school/SIX_PAGER_TEMPLATE.docx"), ("Markdown", "school/SIX_PAGER_TEMPLATE.md")],
        "excel_note": "Excel workbooks use live formulas: change an input and everything recalculates. Values marked "
                      "EXAMPLE are placeholders to replace with finance data.",
    },
}


def materials_html(lang: str) -> str:
    m = MAT[lang]
    a = "" if lang == "ru" else "../"
    cards = []
    for d, title, sub, six, rep, xl in m["runs"]:
        base = f"{a}assets/docs/{d}/"
        def grp(name, items, sub_dir="", kind=""):
            links = "".join(f'<a class="rx-dl{(" rx-main" if (kind == "main" and i == 0) else "")}{" rx-x" if kind == "x" else ""}" '
                            f'href="{base}{sub_dir}{f}" target="_blank" rel="noopener">{n}</a>' for i, (n, f) in enumerate(items))
            return f'<div class="mf-g"><small>{name}</small><div class="rx-links">{links}</div></div>'
        g = m["groups"]
        cards.append(f'<article class="mf rx-r" id="files-{d}"><div class="mf-h"><h3>{title}</h3><span>{sub}</span></div>'
                     + grp(g[0], six, kind="main") + grp(g[1], rep) + grp(g[2], xl, kind="x")
                     + grp(g[3], m["steps"], "steps/") + grp(g[4], m["regs"], "steps/") + "</article>")
    memo_links = "".join(f'<a class="rx-dl{" rx-main" if i == 0 else ""}" href="{a}assets/docs/{f}" target="_blank" rel="noopener">{n}</a>'
                         for i, (n, f) in enumerate(m["memo_links"]))
    return (f'{MARK[0]}\n<section id="sixpager" class="rx" aria-labelledby="mf-h">\n'
            f'<div class="rx-bg" aria-hidden="true"><span class="o1" data-par="-0.10"></span><span class="o2" data-par="0.07"></span><span class="grid"></span></div>\n'
            f'<div class="wrap rx-wrap"><div class="head rx-head rx-r"><div class="label">{m["label"]}</div>'
            f'<h2 id="mf-h">{m["h2"]}</h2><p>{m["p"]}</p></div>\n<div class="mf-list">{"".join(cards)}</div>\n'
            f'<p class="mf-note rx-r" id="excel">{m["excel_note"]}</p>\n'
            f'<article class="mf rx-r" id="memo"><div class="mf-h"><h3>{m["memo_h"]}</h3></div><p class="mf-p">{m["memo_p"]}</p>'
            f'<div class="rx-links">{memo_links}</div></article>\n</div>\n</section>\n{MARK[1]}')


MAT_CSS = r"""
.mf-list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.mf{display:flex;flex-direction:column;gap:16px;padding:28px;border:1px solid rgba(214,210,204,.16);border-radius:22px;background:linear-gradient(160deg,rgba(26,21,17,.92),rgba(18,16,14,.88));min-width:0}
.mf-h{display:flex;flex-direction:column;gap:4px}.mf-h h3{margin:0;font-size:22px;font-weight:500;color:#F1EEE9;padding:0}
.mf-h>span{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:#EE8A3C}
.mf-g{display:flex;flex-direction:column;gap:8px}.mf-g small{font-size:11px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:#8C877F}
.mf-p{margin:0;color:#D6D2CC}.mf-p code{font-family:ui-monospace,Menlo,monospace;font-size:.9em;color:#F1EEE9}
.mf-note{margin:22px 0;color:#8C877F;font-size:14.5px}
#memo.mf{margin-top:8px}
@media (max-width:900px){.mf-list{grid-template-columns:1fr}.mf{padding:20px}}
"""


def apply_materials_built(path: Path, lang: str, cases_mod) -> None:
    text = path.read_text(encoding="utf-8")
    m = MAT[lang]
    a = "" if lang == "ru" else "../"
    runs = cases_mod.section_html(lang, a, landing=False)
    for mk in cases_mod.MARK_HTML:
        runs = runs.replace(mk, "")
    block = walk = None  # noqa
    body = materials_html(lang).replace(MARK[1], "") + "\n" + runs + "\n" + MARK[1]
    pat = re.compile(re.escape(MARK[0]) + r".*?" + re.escape(MARK[1]), re.S)
    if pat.search(text):
        text = pat.sub(lambda _m: body, text, count=1)
    else:
        i = text.find('<div class="hero">')
        j = text.find("<script>\nconst REDUCED")
        if i < 0 or j < 0 or j < i:
            raise RuntimeError(f"{path}: materials bounds not found")
        text = text[:i] + body + "\n\n" + text[j:]
    text = re.sub(r"<title>.*?</title>", f"<title>{m['title']}</title>", text, count=1, flags=re.S)
    for attr in ('name="description"', 'property="og:description"'):
        text = re.sub(rf'<meta {attr} content="[^"]*">', f'<meta {attr} content="{m["desc"]}">', text, count=1)
    text = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{m["title"]}">', text, count=1)
    css = cases_mod.CSS + MAT_CSS + (".pbody .rx{padding:110px 0 60px}.pbody .rx .head{display:flex;flex-direction:column;gap:14px;max-width:820px;margin-bottom:40px}"
                                     ".pbody .rx .head p{color:var(--muted);margin:0}.pbody .rx h2{padding-bottom:0;margin:0}.pbody .rx h2::after{display:none}"
                                     ".pbody .rx .label{font-size:11px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}")
    if MARK_CSS[0] in text:
        text = re.sub(re.escape(MARK_CSS[0]) + r".*?" + re.escape(MARK_CSS[1]), lambda _m: MARK_CSS[0] + css + MARK_CSS[1], text, count=1, flags=re.S)
    else:
        text = text.replace("</style>", MARK_CSS[0] + css + MARK_CSS[1] + "\n</style>", 1)
    text = _h1(text, "mf-h")
    if "var root=document.querySelectorAll('.rx')" not in text:
        text = text.replace("</main>", cases_mod.JS + "</main>", 1)
    path.write_text(text, encoding="utf-8")


HELP = {
    "ru": {
        "toc": "Демо-прогоны ★",
        "h3": "Демо-прогоны: как они сделаны и что посмотреть",
        "body": (
            '<p>Два прогона сделаны 7 декабря в Claude Code на версии 1.5.1, с нуля после <code>install.sh</code>, '
            'в режиме автопрогона (<code>PFS_AUTOPILOT=1</code>: на паузах агент принимает свой рекомендованный вариант и пишет это в журнал). 31 декабря документы перепроверили и исправили, числа ниже — из новой версии:</p>'
            '<ul><li><b>«Удержание подписки домашних тренировок»</b>, на русском: 16 источников, 60 действующих утверждений, 6 вариантов A–F, '
            '7 возражений red team, решение «сначала диагностика, затем “Первые 6 недель”» ждёт утверждения, автопроверка 98/100, 118 критериев из 120. '
            '<a href="demo.html#work">Пошаговый разбор</a> · <a href="assets/docs/fitness/SIX_PAGER.pdf" target="_blank" rel="noopener">six-pager PDF</a> · '
            '<a href="assets/docs/fitness/SIX_PAGER_EN.pdf" target="_blank" rel="noopener">EN</a></li>'
            '<li><b>«Trial-to-paid decline in invoicing SaaS»</b>, целиком на английском: 17 источников, 49 действующих утверждений, 6 вариантов, '
            'решение «триал под цикл счетов агентства после двухнедельной диагностики» ждёт утверждения, автопроверка 98/100, 118 критериев из 120. '
            '<a href="assets/docs/invoicing/SIX_PAGER.pdf" target="_blank" rel="noopener">six-pager PDF</a></li></ul>'
            '<p><b>Что смотреть по порядку:</b> <code>00_brief.md</code> → <code>01_research_plan.md</code> → <code>02_situation.md</code> → '
            '<code>03_options.md</code> → <code>04/05</code> → <code>06_validation_plan.md</code> → <code>07_quality_review.md</code> → '
            '<code>SIX_PAGER</code> и <code>REPORT</code>. Все файлы и реестры — на странице <a href="materials.html">материалов</a>.</p>'
            '<p><b>Как повторить у себя:</b></p>'
            '<pre>$ git clone https://github.com/Fighter90/product-factory-strategist-agent\n$ cd product-factory-strategist-agent &amp;&amp; bash scripts/install.sh\n'
            '$ claude          # затем: /strategist и ваш запрос дословно\n# или вручную:\n$ python3 -m tools.pfs new "Название" "Запрос дословно"\n$ python3 -m tools.pfs finish   # после решения — весь пакет одной командой</pre>'
            '<p><b>Что честно не доделано:</b> компании в кейсах условные, их внутренних данных нет, поэтому два критерия из 120 не выполнены; '
            'оценку по критериям ставил сам агент и код, а не внешний рецензент; часть входов Excel помечена «ПРИМЕР» — их заменяют данными финансов.</p>'),
    },
    "en": {
        "toc": "Demo runs ★",
        "h3": "Demo runs: how they were made and what to look at",
        "body": (
            '<p>Two runs were done on 7 December in Claude Code on version 1.5.1, from a clean <code>install.sh</code>, in autopilot mode '
            '(<code>PFS_AUTOPILOT=1</code>: at each pause the agent accepts its own recommended option and logs it). On 31 December the documents were rechecked and corrected; the numbers below are from the new version:</p>'
            '<ul><li><b>Trial-to-paid decline in invoicing SaaS</b>, entirely in English: 17 sources, 49 active claims, 6 options, '
            'the decision "an agency billing-cycle trial behind a two-week diagnostic gate" awaits approval, automatic check 98/100, 118 of 120 criteria. '
            '<a href="demo.html#work">Step-by-step walkthrough</a> · <a href="../assets/docs/invoicing/SIX_PAGER.pdf" target="_blank" rel="noopener">six-pager PDF</a></li>'
            '<li><b>Home-workout subscription retention</b>, in Russian with an English six-pager: 16 sources, 60 active claims, 6 options, 7 red-team objections, '
            'the decision "diagnostics first, then a First 6 weeks programme" awaits approval, automatic check 98/100, 118 of 120 criteria. '
            '<a href="../assets/docs/fitness/SIX_PAGER_EN.pdf" target="_blank" rel="noopener">six-pager PDF (EN)</a></li></ul>'
            '<p><b>What to read, in order:</b> <code>00_brief.md</code> → <code>01_research_plan.md</code> → <code>02_situation.md</code> → '
            '<code>03_options.md</code> → <code>04/05</code> → <code>06_validation_plan.md</code> → <code>07_quality_review.md</code> → '
            '<code>SIX_PAGER</code> and <code>REPORT</code>. Every file and register is on the <a href="materials.html">materials</a> page.</p>'
            '<p><b>How to repeat it:</b></p>'
            '<pre>$ git clone https://github.com/Fighter90/product-factory-strategist-agent\n$ cd product-factory-strategist-agent &amp;&amp; bash scripts/install.sh\n'
            '$ claude          # then: /strategist and your request verbatim\n# or by hand:\n$ python3 -m tools.pfs new --lang en "Title" "Request verbatim"\n$ python3 -m tools.pfs finish   # after the decision, the whole package in one command</pre>'
            '<p><b>Honest gaps:</b> the companies are illustrative and have no internal data, so two criteria of 120 are not met; the audit is done '
            'by code and by the agent itself, not by an outside reviewer; some Excel inputs are marked EXAMPLE and are replaced with finance data.</p>'),
    },
}


def apply_help_built(path: Path, lang: str) -> None:
    text = path.read_text(encoding="utf-8")
    h = HELP[lang]
    text = re.sub(r'(<a href="#h-demo" lang="\w+">)[^<]*(</a>)', lambda m: m.group(1) + h["toc"] + m.group(2), text, count=1)
    i = text.find('<div class="faq rv" id="h-demo">')
    j = text.find('<div class="faq', i + 10)
    if i < 0 or j < 0:
        raise RuntimeError(f"{path}: #h-demo not found")
    new = (f'<div class="faq rv" id="h-demo"><h3 lang="{lang}">{h["h3"]}</h3>\n      <div lang="{lang}">{h["body"]}</div>\n    </div>\n\n    ')
    text = text[:i] + new + text[j:]
    text = text.replace('(как в демо «Связь для близких»: выбор B «Предупреждение до перебоя»)',
                        '(как в демо-прогоне «Удержание подписки»: сейчас B, затем C «Первые 6 недель»)')
    text = text.replace('(as in the Connection for Loved Ones demo: option B "Warn before the outage" chosen)',
                        '(as in the trial-to-paid demo run: option B, a billing-cycle trial behind a diagnostic gate)')
    path.write_text(text, encoding="utf-8")
