"""Block "Agent runs" (cases) for the landing (section #reports) and the demo page.

Three runs of the agent: two runs of 7 December 2026 revised on 31 December (RU and EN) and the
earlier run from the video overview. Documents are copied from the agent repository
(assets/docs/fitness, assets/docs/invoicing, assets/docs/tutors).

The block is regenerated on every build between markers, so repeated builds are idempotent.
CSS and JS contain no Cyrillic: the EN pages are checked for it.
"""
from __future__ import annotations

import re
from pathlib import Path

MARK_HTML = ("<!--cases:start-->", "<!--cases:end-->")
MARK_CSS = ("/*cases:start*/", "/*cases:end*/")
MARK_JS = ("<!--cases-js:start-->", "<!--cases-js:end-->")

YT = {"ru": "https://youtu.be/zHs_QFyU0k4", "en": "https://youtu.be/hSKOalYlPNY"}

# Facts are taken from the runs: sources.jsonl / claims.jsonl line counts, 03_options.md,
# pfs check (quality), SIX_PAGER.md. Durations are wall-clock times of the autopilot runs.
CASES = [
    {
        "id": "fitness", "dir": "fitness", "lights": ["g", "a", "g", "a", "a"],
        "score": 98,
        "ru": {
            "tag": "Прогон 7 декабря, доработан 31 декабря · русский",
            "scn": "Удержание",
            "title": "Удержание подписки домашних тренировок",
            "ask": "«За последние полгода всё меньше пользователей продлевают подписку после первого месяца. "
                   "Нужно понять, что происходит, что менять в продукте и что сказать пользователям».",
            "find": "Агент честно написал, что внешние данные падение не объясняют. Рекомендация в два шага: "
                    "сначала диагностика по внутренним данным и платёжной механике (вариант B), затем программа "
                    "«Первые 6 недель» (C), если подтвердится падение активации. Программа окупается к концу 2029 года "
                    "только при росте продлений от 3,3 п.п.",
            "big": "39–58%", "big_t": "подписчиков рынок теряет на первом продлении месячной подписки — с источником",
            "stats": [("16", "источников"), ("60", "действующих утверждений"), ("6", "вариантов A–F"), ("118", "критериев из 120")],
            "links": [
                ("Six-pager PDF", "SIX_PAGER.pdf", "main"), ("PDF (EN)", "SIX_PAGER_EN.pdf", ""),
                ("DOCX", "SIX_PAGER.docx", ""), ("Полный отчёт DOCX", "REPORT.docx", ""),
                ("REPORT.md", "REPORT.md", ""), ("Юнит-экономика", "unit_economics.xlsx", "x"),
                ("Когорты", "cohort_retention.xlsx", "x"), ("Роудмап", "roadmap.xlsx", "x"),
                ("Презентация", "deck.html", ""), ("Оценка по критериям", "steps/08_audit.md", ""),
            ],
        },
        "en": {
            "tag": "Run of 7 December, revised 31 December · Russian",
            "scn": "Retention",
            "title": "Home-workout subscription retention",
            "ask": "“Over the last six months fewer users renew after the first month. We need to understand what is "
                   "happening, what to change in the product and what to tell users.”",
            "find": "The agent said plainly that open data does not explain the drop. The advice comes in two steps: "
                    "diagnostics on internal data and payment mechanics first (option B), then a “First 6 weeks” "
                    "programme (C) if the activation drop is confirmed. The programme pays back by the end of 2029 only if "
                    "renewals rise by 3.3 pp or more.",
            "big": "39–58%", "big_t": "of subscribers lost at the first monthly renewal across the market, with a source",
            "stats": [("16", "sources"), ("60", "active claims"), ("6", "options A–F"), ("118", "criteria of 120")],
            "links": [
                ("Six-pager PDF (EN)", "SIX_PAGER_EN.pdf", "main"), ("PDF (RU)", "SIX_PAGER.pdf", ""),
                ("DOCX (EN)", "SIX_PAGER_EN.docx", ""), ("Full report DOCX", "REPORT.docx", ""),
                ("Unit economics", "unit_economics.xlsx", "x"), ("Cohorts", "cohort_retention.xlsx", "x"),
                ("Roadmap", "roadmap.xlsx", "x"), ("Deck", "deck.html", ""), ("Audit by criteria", "steps/08_audit.md", ""),
            ],
        },
    },
    {
        "id": "invoicing", "dir": "invoicing", "lights": ["g", "a", "g", "r", "a"],
        "score": 98,
        "ru": {
            "tag": "Прогон 7 декабря, доработан 31 декабря · английский",
            "scn": "Конверсия триала",
            "title": "Падение конверсии триала в B2B-сервисе счетов",
            "ask": "«Сервис выставления счетов для небольших креативных агентств: из пробного периода в платные "
                   "тарифы переходит меньше аккаунтов, чем год назад». Весь прогон — на английском.",
            "find": "Версия «мы стали дороже» источниками не подтверждается. Цены не трогать; перестроить триал вокруг "
                    "первого реального счёта агентства — после него триал продлевается с 14 до 30 дней. Перед "
                    "запуском — двухнедельная диагностика: дело в составе регистраций или в активации. На условных цифрах план "
                    "за три года уверенно не окупается, поэтому сначала собирается только первая часть.",
            "big": "14 → 30", "big_t": "дней триала после первого реального счёта клиенту",
            "stats": [("17", "источников"), ("49", "действующих утверждений"), ("6", "вариантов A–F"), ("118", "критериев из 120")],
            "links": [
                ("Six-pager PDF", "SIX_PAGER.pdf", "main"), ("DOCX", "SIX_PAGER.docx", ""),
                ("Полный отчёт DOCX", "REPORT.docx", ""), ("REPORT.md", "REPORT.md", ""),
                ("Юнит-экономика", "unit_economics.xlsx", "x"), ("Рынок", "market_sizing.xlsx", "x"),
                ("Рост", "growth_model.xlsx", "x"), ("Когорты", "cohort_retention.xlsx", "x"),
                ("Роудмап", "roadmap.xlsx", "x"), ("Презентация", "deck.html", ""), ("Оценка по критериям", "steps/08_audit.md", ""),
            ],
        },
        "en": {
            "tag": "Run of 7 December, revised 31 December · English",
            "scn": "Trial conversion",
            "title": "Trial-to-paid decline in invoicing SaaS",
            "ask": "“A B2B invoicing SaaS for small creative agencies: fewer trial accounts convert to paid plans "
                   "than a year ago. We need to understand why and decide what to change.”",
            "find": "Open sources do not support “we got too expensive”. Keep pricing; rebuild the trial around "
                    "the agency’s first real invoice, extending it from 14 to 30 days once that invoice is sent. "
                    "A two-week diagnostic gate first checks whether the cause is signup mix or activation. On illustrative "
                    "numbers the plan does not clearly pay back in three years, so only a first slice is built at the start.",
            "big": "14 → 30", "big_t": "trial days once the first real client invoice is sent",
            "stats": [("17", "sources"), ("49", "active claims"), ("6", "options A–F"), ("118", "criteria of 120")],
            "links": [
                ("Six-pager PDF", "SIX_PAGER.pdf", "main"), ("DOCX", "SIX_PAGER.docx", ""),
                ("Full report DOCX", "REPORT.docx", ""), ("REPORT.md", "REPORT.md", ""),
                ("Unit economics", "unit_economics.xlsx", "x"), ("Market", "market_sizing.xlsx", "x"),
                ("Growth", "growth_model.xlsx", "x"), ("Cohorts", "cohort_retention.xlsx", "x"),
                ("Roadmap", "roadmap.xlsx", "x"), ("Deck", "deck.html", ""), ("Audit by criteria", "steps/08_audit.md", ""),
            ],
        },
    },
    {
        "id": "tutors", "dir": "tutors", "lights": None, "score": None,
        "ru": {
            "tag": "Прогон из видео-обзора · v1.5.0",
            "scn": "Повторные покупки",
            "title": "Репетиторы онлайн",
            "ask": "«Доля учеников, которые записываются на второй урок, упала с 46% до 31%». Тот же запрос агент "
                   "прошёл на русском и на английском — это прогон, который показан в видео.",
            "find": "Рекомендация русского прогона — пакет для пары «ученик и репетитор» после первого урока; "
                    "английский прогон предложил программу первого месяца за двухнедельной диагностикой.",
            "big": "46% → 31%", "big_t": "доля повторных записей — исходная проблема из запроса",
            "stats": [("11", "источников"), ("54", "утверждения"), ("6", "вариантов")],
            "links": [
                ("Six-pager PDF", "SIX_PAGER.pdf", "main"), ("DOCX", "SIX_PAGER.docx", ""),
                ("PDF англ. прогона", "SIX_PAGER_EN.pdf", ""), ("DOCX англ. прогона", "SIX_PAGER_EN.docx", ""),
                ("Отчёт англ. прогона", "REPORT_EN.md", ""), ("Роудмап", "roadmap.xlsx", "x"),
                ("Видео", YT["ru"], "v"),
            ],
        },
        "en": {
            "tag": "Run from the video overview · v1.5.0",
            "scn": "Repeat purchases",
            "title": "Online tutors",
            "ask": "“The share of students who book a second lesson fell from 46% to 31%.” The agent ran the same "
                   "request in Russian and in English; this is the run shown in the video.",
            "find": "The English run advises a first-month programme behind a two-week diagnostic gate; the Russian "
                    "run chose a package for the student and tutor pair after the first lesson.",
            "big": "46% → 31%", "big_t": "repeat bookings, the problem from the request",
            "stats": [("10", "sources"), ("46", "claims"), ("5", "options")],
            "links": [
                ("Six-pager PDF", "SIX_PAGER_EN.pdf", "main"), ("DOCX", "SIX_PAGER_EN.docx", ""),
                ("Full report", "REPORT_EN.md", ""), ("Russian run PDF", "SIX_PAGER.pdf", ""),
                ("Roadmap", "roadmap.xlsx", "x"), ("Video", YT["en"], "v"),
            ],
        },
    },
]

TXT = {
    "ru": {
        "label": "Прогоны агента",
        "h2": 'Три настоящих прогона&nbsp;— <span class="acc">с документами</span>',
        "lead": "Два прогона, на русском и на английском, агент сделал 7 декабря в Claude Code. 31 декабря мы их перепроверили "
                "и доработали: исправили экономику, сроки и источники, список правок есть в файле ревью. Третий прогон — "
                "из видео-обзора. Компании и их цифры условные, внешние источники настоящие. Оценка по 120 критериям — "
                "самопроверка по нашему списку, внешнего рецензента не было.",
        "q": "Запрос руководителя", "f": "Что решил агент", "score": "качество", "of": "из 100",
        "lights": "Светофор готовности", "lnames": ["Доказательства", "Расчёты", "Red team", "Пробелы", "Решение"],
        "docs": "Документы прогона", "sheet": "6 Pager · Gate 1",
        "arch": "Архив: ранние версии формата —",
        "arch_links": [("детская школа программирования, Gate 1", "school/SIX_PAGER.pdf"),
                       ("«Связь для близких», Gate 1", "svyaz/gate1/SIX_PAGER.pdf")],
        "walk": ("пошаговый разбор «Связи для близких»", "demo.html#work"),
    },
    "en": {
        "label": "Agent runs",
        "h2": 'Three real runs&nbsp;— <span class="acc">with their documents</span>',
        "lead": "The agent did two runs, in Russian and in English, on 7 December in Claude Code. On 31 December we rechecked and "
                "revised them: economics, dates and sources were corrected, and the review file lists the changes. The "
                "third run is from the video overview. The companies and their numbers are illustrative; the outside "
                "sources are real. The 120-criteria score is a self-check against our own list; there was no outside reviewer.",
        "q": "The product lead's request", "f": "What the agent concluded", "score": "quality", "of": "of 100",
        "lights": "Readiness traffic light", "lnames": ["Evidence", "Calculations", "Red team", "Gaps", "Decision"],
        "docs": "Run documents", "sheet": "6 Pager · Gate 1",
        "arch": "Archive: earlier versions of the format —",
        "arch_links": [("kids' coding school, Gate 1", "school/SIX_PAGER.pdf"),
                       ("Connection for Loved Ones, Gate 1", "svyaz/gate1/SIX_PAGER.pdf")],
        "walk": ("the step-by-step walkthrough", "demo.html#work"),
    },
}

ICON = {
    "": '<path d="M4 2.5h5.5L12 5v8.5H4z M9.5 2.5V5H12" stroke="currentColor" stroke-width="1.3" fill="none" stroke-linejoin="round"/>',
    "main": '<path d="M8 2.5v8M4.5 7.5 8 11l3.5-3.5M3.5 13.5h9" stroke="currentColor" stroke-width="1.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    "x": '<path d="M2.5 3.5h11v9h-11zM2.5 6.5h11M2.5 9.5h11M6.5 3.5v9" stroke="currentColor" stroke-width="1.2" fill="none"/>',
    "v": '<path d="M5.5 4v8l6.5-4z" fill="currentColor"/>',
}

LIGHT = {"g": "#5FBF77", "a": "#E8B34B", "r": "#E0624B"}


def _esc_attr(s: str) -> str:
    return s.replace("&", "&amp;").replace('"', "&quot;")


def _case_html(c: dict, lang: str, a: str, idx: int) -> str:
    t, T = c[lang], TXT[lang]
    base = f"{a}assets/docs/{c['dir']}/"
    links = []
    for name, href, kind in t["links"]:
        url = href if href.startswith("http") else base + href
        cls = "rx-dl rx-main" if kind == "main" else ("rx-dl rx-x" if kind == "x" else "rx-dl")
        links.append(f'<a class="{cls}" href="{url}" target="_blank" rel="noopener">'
                     f'<svg viewBox="0 0 16 16" aria-hidden="true">{ICON[kind]}</svg>{name}</a>')
    stats = []
    for s in t["stats"]:
        num, label = s[0], s[1]
        pre = s[2] if len(s) > 2 else ""
        stats.append(f'<div class="rx-stat"><b>{pre}<span data-count="{num}">{num}</span></b><span>{label}</span></div>')
    # visual: a stack of sheets with the first page of the six-pager, score ring and traffic light
    if c["score"] is not None:
        circ = 2 * 3.14159 * 34
        off = circ * (1 - c["score"] / 100)
        ring = (f'<div class="rx-ring" style="--off:{off:.1f};--circ:{circ:.1f}"><svg viewBox="0 0 80 80" aria-hidden="true">'
                f'<circle cx="40" cy="40" r="34" class="bg"/><circle cx="40" cy="40" r="34" class="fg"/></svg>'
                f'<div><b data-count="{c["score"]}">{c["score"]}</b><small>{T["of"]}</small></div></div>')
        ring_l = f'<div class="rx-ringl">{T["score"]}<br>pfs check</div>'
    else:
        ring = ('<div class="rx-ring rx-play"><svg viewBox="0 0 80 80" aria-hidden="true"><circle cx="40" cy="40" r="34" class="bg"/>'
                '</svg><div><b>&#9654;</b></div></div>')
        ring_l = f'<div class="rx-ringl">{"видео-обзор" if lang == "ru" else "video overview"}<br>RU · EN</div>'

    if c["lights"]:
        dots = "".join(f'<li><i style="background:{LIGHT[k]};box-shadow:0 0 10px {LIGHT[k]}66"></i>{n}</li>'
                       for k, n in zip(c["lights"], T["lnames"]))
        lights = f'<div class="rx-lt"><small>{T["lights"]}</small><ul>{dots}</ul></div>'
    else:
        lights = ('<div class="rx-lt"><small>RU + EN</small><ul><li><i style="background:#EE8A3C"></i>'
                  + ("Русский прогон" if lang == "ru" else "Russian run")
                  + '</li><li><i style="background:#EE8A3C"></i>'
                  + ("Английский прогон" if lang == "ru" else "English run") + '</li></ul></div>')
    title_short = t["title"]
    visual = (f'<div class="rx-vis" data-tilt>\n'
              f'  <div class="rx-sheet s3" data-depth="18"></div><div class="rx-sheet s2" data-depth="34"></div>\n'
              f'  <div class="rx-sheet s1" data-depth="52">\n'
              f'    <div class="rx-sh-top"><span>{T["sheet"]}</span><span class="rx-dot"></span></div>\n'
              f'    <div class="rx-sh-title">{title_short}</div>\n'
              f'    <div class="rx-sh-lines"><i></i><i></i><i class="s"></i></div>\n'
              f'    <div class="rx-sh-big"><b>{t["big"]}</b><span>{t["big_t"]}</span></div>\n'
              f'    {lights}\n'
              f'    <div class="rx-sh-foot">{ring}{ring_l}</div>\n'
              f'  </div>\n'
              f'</div>')
    flip = " rx-flip" if idx % 2 else ""
    return (f'<article class="rx-case rx-r{flip}" id="run-{c["id"]}">\n'
            f'  <div class="rx-body">\n'
            f'    <div class="rx-tags"><span class="rx-tag hot">{t["tag"]}</span><span class="rx-tag">{t["scn"]}</span></div>\n'
            f'    <h3>{t["title"]}</h3>\n'
            f'    <div class="rx-q"><small>{T["q"]}</small><p>{t["ask"]}</p></div>\n'
            f'    <div class="rx-f"><small>{T["f"]}</small><p>{t["find"]}</p></div>\n'
            f'    <div class="rx-stats">{"".join(stats)}</div>\n'
            f'    <div class="rx-docs"><small>{T["docs"]}</small><div class="rx-links">{"".join(links)}</div></div>\n'
            f'  </div>\n'
            f'  {visual}\n'
            f'</article>')


def section_html(lang: str, a: str, *, landing: bool) -> str:
    """lang — page language; a — prefix to the site root ('' or '../')."""
    T = TXT[lang]
    cases = "\n".join(_case_html(c, lang, a, i) for i, c in enumerate(CASES))
    arch = " · ".join(f'<a href="{a}assets/docs/{href}" target="_blank" rel="noopener">{n}</a>'
                      for n, href in T["arch_links"])
    walk_href = T["walk"][1] if landing else "#work"
    arch += f' · <a href="{walk_href}">{T["walk"][0]}</a>'
    head = (f'    <div class="head rx-head rx-r">\n      <div class="label">{T["label"]}</div>\n'
            f'      <h2 id="rep-h">{T["h2"]}</h2>\n      <p>{T["lead"]}</p>\n    </div>\n')
    inner = (f'<div class="rx-bg" aria-hidden="true"><span class="o1" data-par="-0.12"></span>'
             f'<span class="o2" data-par="0.08"></span><span class="o3" data-par="-0.05"></span><span class="grid"></span></div>\n'
             f'  <div class="wrap rx-wrap">\n{head}    <div class="rx-list">\n{cases}\n    </div>\n'
             f'  </div>\n')
    if landing:
        return (f'{MARK_HTML[0]}\n<section id="reports" class="rx" aria-labelledby="rep-h">\n  {inner}</section>\n{MARK_HTML[1]}')
    return (f'{MARK_HTML[0]}\n<section id="runs" class="rx" aria-labelledby="rep-h">\n  {inner}</section>\n{MARK_HTML[1]}')


CSS = r"""
/* agent runs block: parallax, reveal, counters (respects reduced motion) */
.rx{position:relative;overflow:hidden;isolation:isolate}
.rx .rx-wrap{position:relative;z-index:2}
.rx-bg{position:absolute;inset:0;z-index:0;pointer-events:none}
.rx-bg span{position:absolute;border-radius:50%;filter:blur(90px);will-change:transform}
.rx-bg .o1{width:min(520px,80vw);height:min(520px,80vw);left:-160px;top:6%;background:radial-gradient(circle,rgba(238,138,60,.20),transparent 65%)}
.rx-bg .o2{width:min(620px,90vw);height:min(620px,90vw);right:-220px;top:38%;background:radial-gradient(circle,rgba(232,179,75,.13),transparent 65%)}
.rx-bg .o3{width:min(460px,70vw);height:min(460px,70vw);left:30%;bottom:-180px;background:radial-gradient(circle,rgba(238,138,60,.12),transparent 65%)}
.rx-bg .grid{inset:0;border-radius:0;filter:none;background-image:radial-gradient(rgba(214,210,204,.07) 1px,transparent 1px);background-size:28px 28px;-webkit-mask-image:linear-gradient(180deg,transparent,#000 18%,#000 82%,transparent);mask-image:linear-gradient(180deg,transparent,#000 18%,#000 82%,transparent)}
.rx .rx-head{margin-bottom:56px}
.rx .rx-h1{font-size:clamp(32px,4.6vw,54px);line-height:1.08;letter-spacing:-.02em;font-weight:500;color:#F1EEE9;margin:0}
.rx .rx-head code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:.9em;color:#F1EEE9;background:rgba(238,138,60,.12);border:1px solid rgba(238,138,60,.28);padding:1px 7px;border-radius:7px}
.rx-list{display:flex;flex-direction:column;gap:28px}
.rx-case{position:relative;display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.9fr);gap:40px;align-items:center;padding:38px;border:1px solid rgba(214,210,204,.16);border-radius:26px;background:linear-gradient(160deg,rgba(26,21,17,.92),rgba(18,16,14,.88));box-shadow:0 30px 80px rgba(0,0,0,.35);overflow:hidden}
.rx-case::before{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;background:radial-gradient(520px circle at var(--mx,80%) var(--my,10%),rgba(238,138,60,.13),transparent 55%);transition:opacity .4s}
.rx-case::after{content:"";position:absolute;inset:-1px;border-radius:inherit;padding:1px;pointer-events:none;background:linear-gradient(130deg,rgba(238,138,60,.55),transparent 35%,transparent 65%,rgba(232,179,75,.35));-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;opacity:.55}
.rx-case.rx-flip{grid-template-columns:minmax(0,.9fr) minmax(0,1.25fr)}
.rx-case.rx-flip .rx-body{order:2}
.rx-body{position:relative;display:flex;flex-direction:column;gap:18px;min-width:0}
.rx-tags{display:flex;flex-wrap:wrap;gap:8px}
.rx-tag{font-size:11.5px;font-weight:500;letter-spacing:.08em;text-transform:uppercase;padding:5px 11px;border:1px solid rgba(214,210,204,.18);border-radius:999px;color:#8C877F}
.rx-tag.hot{color:#1A0E05;background:#EE8A3C;border-color:transparent}
.rx-case h3{font-size:clamp(22px,2.4vw,30px);line-height:1.15;letter-spacing:-.01em;color:#F1EEE9;margin:0;font-weight:500}
.rx-q,.rx-f{display:flex;flex-direction:column;gap:6px}
.rx-q small,.rx-f small,.rx-docs small,.rx-lt small{font-size:11px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:#8C877F}
.rx-q p{margin:0;padding-left:14px;border-left:2px solid rgba(238,138,60,.6);color:#D6D2CC;font-size:15.5px;line-height:1.55;font-style:italic}
.rx-f p{margin:0;color:#D6D2CC;font-size:15.5px;line-height:1.6}
.rx-stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(110px,1fr));gap:10px}
.rx-stat{padding:12px 14px;border:1px solid rgba(214,210,204,.12);border-radius:14px;background:rgba(11,10,9,.45)}
.rx-stat b{display:block;font-size:26px;font-weight:500;color:#F1EEE9;font-variant-numeric:tabular-nums;line-height:1.1}
.rx-stat>span{font-size:12.5px;color:#8C877F}
.rx-stat b span{font:inherit;color:inherit}
.rx-docs{display:flex;flex-direction:column;gap:10px}
.rx-links{display:flex;flex-wrap:wrap;gap:8px}
.rx .rx-dl{display:inline-flex;align-items:center;gap:7px;min-height:38px;padding:0 13px;border:1px solid rgba(214,210,204,.18);border-radius:999px;font-size:13.5px;color:#D6D2CC;text-decoration:none;background:rgba(11,10,9,.35);transition:border-color .2s,color .2s,background .2s,transform .2s}
.rx .rx-dl svg{width:14px;height:14px;flex:none;color:#8C877F;transition:color .2s}
.rx .rx-dl:hover{border-color:rgba(238,138,60,.7);color:#F1EEE9;transform:translateY(-1px);text-decoration:none}
.rx .rx-dl:hover svg{color:#EE8A3C}
.rx .rx-dl.rx-main{background:#EE8A3C;color:#1A0E05;border-color:transparent;font-weight:500}
.rx .rx-dl.rx-main svg{color:#1A0E05}
.rx .rx-dl.rx-main:hover{filter:brightness(1.08);color:#1A0E05}
.rx .rx-dl.rx-x svg{color:#5FBF77}
.rx-vis{position:relative;height:500px;perspective:1100px;transform-style:preserve-3d}
.rx-vis>.rx-sheet{position:absolute;left:50%;top:50%;width:min(330px,86%);height:460px;margin-left:calc(min(330px,86%) / -2);margin-top:-230px;border-radius:16px;transition:transform .5s cubic-bezier(.2,.7,.2,1)}
.rx-sheet.s3{background:#1C1915;border:1px solid rgba(214,210,204,.10);transform:translate3d(26px,18px,-60px) rotate(7deg)}
.rx-sheet.s2{background:#221E1A;border:1px solid rgba(214,210,204,.12);transform:translate3d(12px,8px,-30px) rotate(3deg)}
.rx-sheet.s1{background:linear-gradient(170deg,#F4F0EA,#E7E1D8);color:#1B1714;padding:22px 22px 18px;display:flex;flex-direction:column;gap:13px;box-shadow:0 40px 70px rgba(0,0,0,.55),0 0 0 1px rgba(255,255,255,.06);transform:rotate(-2deg)}
.rx-sh-top{display:flex;justify-content:space-between;align-items:center;font-size:10.5px;letter-spacing:.14em;text-transform:uppercase;color:#7A7168}
.rx-dot{width:9px;height:9px;border-radius:50%;background:#EE8A3C;box-shadow:0 0 0 4px rgba(238,138,60,.2)}
.rx-sh-title{font-family:Georgia,"Times New Roman",serif;font-size:20px;line-height:1.2;font-weight:700;color:#14110E}
.rx-sh-lines{display:flex;flex-direction:column;gap:6px}
.rx-sh-lines i{display:block;height:5px;border-radius:3px;background:rgba(27,23,20,.13)}
.rx-sh-lines i.s{width:62%}
.rx-sh-big{display:flex;flex-direction:column;gap:3px;padding:10px 12px;border-radius:10px;background:rgba(238,138,60,.13);border:1px solid rgba(238,138,60,.35)}
.rx-sh-big b{font-size:26px;line-height:1.05;color:#B35A17;font-weight:700;letter-spacing:-.01em}
.rx-sh-big span{font-size:11.5px;line-height:1.35;color:#4A423A}
.rx-lt small{color:#7A7168!important;font-size:9.5px!important}
.rx-lt ul{list-style:none;margin:5px 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:3px 10px}
.rx-lt li{display:flex;align-items:center;gap:6px;font-size:11px;color:#3A332D}
.rx-lt i{width:8px;height:8px;border-radius:50%;flex:none}
.rx-sh-foot{margin-top:auto;display:flex;align-items:center;gap:10px}
.rx-ring{position:relative;width:58px;height:58px;flex:none}
.rx-ring svg{width:100%;height:100%;transform:rotate(-90deg)}
.rx-ring circle{fill:none;stroke-width:7}
.rx-ring .bg{stroke:rgba(27,23,20,.12)}
.rx-ring .fg{stroke:#EE8A3C;stroke-linecap:round;stroke-dasharray:var(--circ);stroke-dashoffset:var(--off)}
.rx-ring div{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1}
.rx-ring b{font-size:17px;color:#14110E}
.rx-ring small{font-size:8px;color:#7A7168;margin-top:2px}
.rx-play b{color:#EE8A3C!important;font-size:18px!important;transform:translateX(2px)}
.rx-ringl{font-size:10.5px;line-height:1.3;color:#7A7168;text-transform:uppercase;letter-spacing:.1em}
.rx-arch{margin:34px 0 0;font-size:14px;color:#8C877F}
.rx .rx-arch a{color:#D6D2CC;text-decoration:underline;text-decoration-color:rgba(238,138,60,.5);text-underline-offset:3px}
.rx .rx-arch a:hover{color:#EE8A3C}
/* reveal */
.rx.js .rx-r{opacity:0;transform:translateY(34px);transition:opacity .9s cubic-bezier(.2,.7,.2,1),transform .9s cubic-bezier(.2,.7,.2,1)}
.rx.js .rx-r.in{opacity:1;transform:none}
.rx.js .rx-case .rx-sheet.s1{transform:rotate(-2deg) translateY(40px);opacity:0;transition:transform 1.1s cubic-bezier(.2,.7,.2,1) .15s,opacity .8s ease .15s}
.rx.js .rx-case.in .rx-sheet.s1{transform:rotate(-2deg);opacity:1}
.rx.js .rx-case.tilt .rx-sheet,.rx.js .rx-case.tilt .rx-sheet.s1{transition:transform .35s cubic-bezier(.2,.7,.2,1);opacity:1}
.rx.js .rx-ring .fg{stroke-dashoffset:var(--circ);transition:stroke-dashoffset 1.6s cubic-bezier(.2,.7,.2,1) .5s}
.rx.js .rx-case.in .rx-ring .fg{stroke-dashoffset:var(--off)}
.rx.js .rx-case .rx-dot{animation:rxPulse 2.4s ease-in-out infinite}
@keyframes rxPulse{0%,100%{box-shadow:0 0 0 4px rgba(238,138,60,.2)}50%{box-shadow:0 0 0 9px rgba(238,138,60,0)}}
@media (max-width:900px){
  .rx-case,.rx-case.rx-flip{grid-template-columns:1fr;gap:28px;padding:24px}
  .rx-case.rx-flip .rx-body{order:0}
  .rx-vis{height:500px}
}
@media (max-width:480px){
  .rx-vis{height:480px}
  .rx-vis>.rx-sheet{height:450px;margin-top:-225px}
  .rx-sh-big b{font-size:22px}
  .rx-stat b{font-size:22px}
}
@media (prefers-reduced-motion:reduce){
  .rx.js .rx-r,.rx.js .rx-case .rx-sheet.s1{opacity:1!important;transform:none!important;transition:none!important}
  .rx.js .rx-ring .fg{stroke-dashoffset:var(--off)!important;transition:none!important}
  .rx-bg span{transform:none!important}
  .rx.js .rx-case .rx-dot{animation:none}
}
"""

JS = r"""
<script>
(function(){
  var root=document.querySelectorAll('.rx');if(!root.length)return;
  var RM=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  root.forEach(function(r){r.classList.add('js')});
  function count(el){
    var to=parseInt(el.getAttribute('data-count'),10);if(isNaN(to)||RM){return}
    var t0=null,d=1300;el.textContent='0';
    function step(t){if(!t0)t0=t;var k=Math.min(1,(t-t0)/d);k=1-Math.pow(1-k,3);el.textContent=Math.round(to*k);if(k<1)requestAnimationFrame(step)}
    requestAnimationFrame(step);
  }
  var io=new IntersectionObserver(function(es){es.forEach(function(e){
    if(!e.isIntersecting)return;var el=e.target;el.classList.add('in');io.unobserve(el);
    el.querySelectorAll('[data-count]').forEach(count);
  })},{threshold:.18,rootMargin:'0px 0px -6% 0px'});
  document.querySelectorAll('.rx .rx-r').forEach(function(el){io.observe(el)});
  setTimeout(function(){document.querySelectorAll('.rx .rx-r:not(.in)').forEach(function(el){
    var b=el.getBoundingClientRect();if(b.top<innerHeight&&b.bottom>0){el.classList.add('in')}})},1500);
  if(RM)return;
  var orbs=[].slice.call(document.querySelectorAll('.rx-bg [data-par]'));
  var cases=[].slice.call(document.querySelectorAll('.rx-case'));
  var ticking=false;
  function onScroll(){if(ticking)return;ticking=true;requestAnimationFrame(function(){
    orbs.forEach(function(o){var s=o.closest('.rx').getBoundingClientRect();var f=parseFloat(o.getAttribute('data-par'));
      o.style.transform='translate3d(0,'+((s.top)*f).toFixed(1)+'px,0)'});
    cases.forEach(function(c){var b=c.getBoundingClientRect();var p=(b.top+b.height/2-innerHeight/2)/innerHeight;
      var v=c.querySelector('.rx-vis');if(v&&innerWidth>900)v.style.transform='translate3d(0,'+(p*-38).toFixed(1)+'px,0)'});
    ticking=false})}
  addEventListener('scroll',onScroll,{passive:true});onScroll();
  if(!matchMedia('(pointer:fine)').matches)return;
  cases.forEach(function(c){
    var vis=c.querySelector('[data-tilt]');var sheets=vis?[].slice.call(vis.querySelectorAll('[data-depth]')):[];
    c.addEventListener('mousemove',function(e){
      c.classList.add('tilt');
      var b=c.getBoundingClientRect(),x=(e.clientX-b.left)/b.width,y=(e.clientY-b.top)/b.height;
      c.style.setProperty('--mx',(x*100)+'%');c.style.setProperty('--my',(y*100)+'%');
      sheets.forEach(function(s){var d=parseFloat(s.getAttribute('data-depth'));
        var base=s.classList.contains('s1')?[0,0,0,-2]:s.classList.contains('s2')?[12,8,-30,3]:[26,18,-60,7];
        s.style.transform='rotateY('+((x-.5)*9).toFixed(1)+'deg) rotateX('+((.5-y)*7).toFixed(1)+'deg) translate3d('+(base[0]+(x-.5)*d*.3).toFixed(1)+'px,'+(base[1]+(y-.5)*d*.3).toFixed(1)+'px,'+base[2]+'px) rotate('+base[3]+'deg)'});
    });
    c.addEventListener('mouseleave',function(){sheets.forEach(function(s){s.style.transform=''})});
  });
})();
</script>
"""


def _put_between(text: str, marks: tuple, payload: str, anchor: str, before: bool = True) -> str:
    """Replace the marked block or insert it next to anchor (first occurrence)."""
    start, end = marks
    block = f"{start}{payload}{end}"
    pat = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if pat.search(text):
        return pat.sub(lambda _m: block, text, count=1)
    i = text.find(anchor)
    if i < 0:
        raise RuntimeError(f"anchor not found: {anchor!r}")
    if not before:
        i += len(anchor)
    return text[:i] + block + "\n" + text[i:]


REPORTS_RE = re.compile(r'<section id="reports"[^>]*>.*?</section>', re.S)


def apply_landing(path: Path, lang: str) -> None:
    a = "" if lang == "ru" else "../"
    text = path.read_text(encoding="utf-8")
    html = section_html(lang, a, landing=True)
    pat = re.compile(re.escape(MARK_HTML[0]) + r".*?" + re.escape(MARK_HTML[1]), re.S)
    if pat.search(text):
        text = pat.sub(lambda _m: html, text, count=1)
    else:
        if not REPORTS_RE.search(text):
            raise RuntimeError(f"{path}: no #reports section")
        text = REPORTS_RE.sub(lambda _m: html, text, count=1)
    text = _put_between(text, MARK_CSS, CSS, "</style>")
    text = _put_between(text, MARK_JS, JS, "</body>")
    path.write_text(text, encoding="utf-8")


def apply_demo_template(path: Path) -> None:
    """site_src/demo.html: the bilingual block goes above the walkthrough; build_site keeps one language."""
    text = path.read_text(encoding="utf-8")
    ru = section_html("ru", "", landing=False).replace('class="rx"', 'class="rx" lang="ru"', 1)
    en = section_html("en", "", landing=False).replace('class="rx"', 'class="rx" lang="en"', 1)
    # two sections, one per language; ids must stay unique after filtering, so both use #runs
    for m in MARK_HTML:
        ru = ru.replace(m, "")
        en = en.replace(m, "")
    # marks where the old walkthrough starts; scripts/walkthrough.py replaces everything from here in the built page
    divider = '\n<div class="rx-div"></div>\n'
    payload = "\n" + ru.strip() + "\n" + en.strip() + divider
    text = _put_between(text, MARK_HTML, payload, '<div id="bar"></div>', before=False)
    css = CSS + (".pbody .rx{padding:96px 0 70px;border-top:0}.pbody .rx .head{display:flex;flex-direction:column;gap:14px;max-width:820px}"
                 ".pbody .rx .head p{color:var(--muted);margin:0}.pbody .rx h2{padding-bottom:0;margin:0}.pbody .rx h2::after{display:none}"
                 ".pbody .rx .label{font-size:11px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}"
                 ".rx-div{position:relative;z-index:2;padding:40px 0 0;border-top:1px solid rgba(214,210,204,.12)}"
                 ".rx-div .wrap{display:flex;flex-direction:column;gap:10px}.rx-div h2{margin:0;padding:0}.rx-div h2::after{display:none}"
                 ".rx-div .label{font-size:11px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}\n")
    text = _put_between(text, MARK_CSS, css, "</style>")
    text = _put_between(text, MARK_JS, JS, "</main>")
    path.write_text(text, encoding="utf-8")
