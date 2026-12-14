#!/usr/bin/env python3
"""Render clean, theme-aware HTML visual dashboards for Sweep (plan & results).

Outputs a self-contained HTML document designed for T3 Code's html_preview + html_render
(no html/body background, theme CSS variables, fluid 728px desktop / 390px mobile layout).
"""
import argparse
import html
import json
import pathlib
import sys


def esc(val):
    return html.escape(str(val if val is not None else ''), quote=True)


def clamp_pct(val):
    try:
        return max(0.0, min(100.0, float(val)))
    except (TypeError, ValueError):
        return 0.0


COMMON_CSS = """
  *, *::before, *::after { box-sizing: border-box; }
  html, body {
    margin: 0;
    padding: 0;
    font-family: var(--font-sans, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif);
    color: var(--foreground, #111827);
    line-height: 1.4;
    -webkit-font-smoothing: antialiased;
  }
  .wrap { display: flex; flex-direction: column; gap: 12px; width: 100%; }
  .sec-head { display: flex; align-items: center; justify-content: space-between; gap: 8px; flex-wrap: wrap; }
  .sec-title {
    font-size: 11px; font-weight: 700; letter-spacing: 0.04em;
    text-transform: uppercase; color: var(--muted-foreground, #6b7280);
  }
  .sec-meta { font-size: 11px; color: var(--muted-foreground, #6b7280); }
  .hero-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(270px, 1fr)); gap: 10px; }
  .card {
    background: var(--card, #ffffff);
    border: 1px solid var(--border, #e5e7eb);
    border-radius: var(--radius, 10px);
    padding: 15px 16px;
    display: flex; flex-direction: column; gap: 10px;
  }
  .card.ok-tint {
    border-color: color-mix(in srgb, var(--success, #16a34a) 35%, var(--border, #e5e7eb));
    background: color-mix(in srgb, var(--success, #16a34a) 6%, var(--card, #ffffff));
  }
  .card.warn-tint {
    border-color: color-mix(in srgb, var(--warning, #d97706) 35%, var(--border, #e5e7eb));
    background: var(--warning-surface, color-mix(in srgb, var(--warning, #d97706) 7%, var(--card, #ffffff)));
  }
  .card-head { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
  .card-title { font-size: 13px; font-weight: 700; color: var(--foreground, #111827); }
  .pill {
    font-size: 10px; font-weight: 700; padding: 2px 8px; border-radius: 999px;
    letter-spacing: 0.03em; text-transform: uppercase; white-space: nowrap;
  }
  .pill-ok { background: color-mix(in srgb, var(--success, #16a34a) 15%, transparent); color: var(--success, #15803d); }
  .pill-warn { background: color-mix(in srgb, var(--warning, #d97706) 16%, transparent); color: var(--warning, #b45309); }
  .pill-info { background: color-mix(in srgb, var(--info, #2563eb) 14%, transparent); color: var(--info, #1d4ed8); }
  .pill-err { background: var(--destructive-surface, color-mix(in srgb, var(--destructive, #dc2626) 14%, transparent)); color: var(--destructive, #b91c1c); }

  .ba-row { display: flex; align-items: baseline; gap: 7px; flex-wrap: wrap; }
  .ba-old { font-size: 17px; font-weight: 600; color: var(--muted-foreground, #6b7280); }
  .ba-arrow { font-size: 15px; color: var(--muted-foreground, #9ca3af); }
  .ba-new { font-size: 24px; font-weight: 800; letter-spacing: -0.025em; color: var(--success, #15803d); line-height: 1.1; }
  .ba-new.warn { color: var(--warning, #b45309); }
  .ba-unit { font-size: 12px; font-weight: 500; color: var(--muted-foreground, #6b7280); }

  .bar-group { display: flex; flex-direction: column; gap: 7px; }
  .bar-item { display: flex; flex-direction: column; gap: 3px; }
  .bar-lbl { display: flex; justify-content: space-between; font-size: 11px; color: var(--muted-foreground, #6b7280); gap: 8px; }
  .bar-lbl strong { color: var(--foreground, #111827); font-weight: 600; }
  .track {
    height: 10px; width: 100%; border-radius: 999px;
    background: var(--secondary, #e5e7eb); overflow: hidden; display: flex;
  }
  .seg { height: 100%; }
  .seg-used { background: color-mix(in srgb, var(--muted-foreground, #64748b) 42%, transparent); }
  .seg-free { background: var(--success, #16a34a); }
  .seg-gain { background: var(--info, #2563eb); }
  .seg-deep { background: var(--chart-4, #7c3aed); }
  .seg-sys { background: color-mix(in srgb, var(--muted-foreground, #64748b) 55%, transparent); }
  .seg-t3 { background: var(--chart-4, #7c3aed); }
  .seg-chrome { background: var(--warning, #d97706); }
  .seg-comp { background: var(--info, #2563eb); }

  .legend { display: flex; flex-wrap: wrap; gap: 6px 12px; font-size: 11px; color: var(--muted-foreground, #6b7280); }
  .leg-item { display: inline-flex; align-items: center; gap: 5px; }
  .swatch { width: 8px; height: 8px; border-radius: 2px; flex-shrink: 0; }

  .callout {
    padding: 9px 11px; border-radius: 8px; font-size: 11.5px; line-height: 1.45;
    background: var(--warning-surface, color-mix(in srgb, var(--warning, #d97706) 8%, transparent));
    border: 1px solid color-mix(in srgb, var(--warning, #d97706) 28%, var(--border, #e5e7eb));
    color: var(--foreground, #1f2937);
  }
  .callout strong { color: var(--foreground, #111827); }

  /* 6-surface strip */
  .strip-6 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; }
  .s-tile {
    background: var(--card, #ffffff);
    border: 1px solid var(--border, #e5e7eb);
    border-radius: 8px;
    padding: 9px 11px;
    display: flex; flex-direction: column; gap: 3px;
  }
  .s-top { display: flex; align-items: center; justify-content: space-between; gap: 6px; }
  .s-name { font-size: 11.5px; font-weight: 700; color: var(--foreground, #111827); }
  .s-val { font-size: 13px; font-weight: 700; color: var(--foreground, #111827); }
  .s-sub { font-size: 10.5px; color: var(--muted-foreground, #6b7280); }

  /* Proportional bar chart */
  .chart-rows { display: flex; flex-direction: column; gap: 9px; }
  .chart-row {
    display: grid; grid-template-columns: 24px minmax(150px, 1.3fr) minmax(120px, 1.4fr) 66px;
    align-items: center; gap: 10px;
  }
  .num {
    width: 22px; height: 22px; border-radius: 6px;
    background: var(--foreground, #111827); color: var(--background, #ffffff);
    font-size: 11px; font-weight: 700; display: grid; place-items: center; flex-shrink: 0;
  }
  .num.opt { background: var(--chart-4, #7c3aed); }
  .c-name { font-size: 12.5px; font-weight: 600; color: var(--foreground, #111827); }
  .c-sub { font-size: 11px; color: var(--muted-foreground, #6b7280); }
  .hbar-track { height: 14px; width: 100%; border-radius: 6px; background: var(--secondary, #f3f4f6); overflow: hidden; }
  .hbar-fill { height: 100%; border-radius: 6px; }
  .c-size { font-size: 12.5px; font-weight: 700; text-align: right; font-variant-numeric: tabular-nums; }

  /* 2x2 action / result grid */
  .grid-2 { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }
  .mini-card {
    background: color-mix(in srgb, var(--secondary, #f3f4f6) 55%, transparent);
    border: 1px solid color-mix(in srgb, var(--border, #e5e7eb) 85%, transparent);
    border-radius: 8px; padding: 10px 11px;
    display: flex; align-items: flex-start; gap: 9px;
  }
  .tag-sm {
    font-size: 9.5px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em;
    padding: 2px 6px; border-radius: 5px; display: inline-block; margin-bottom: 3px;
  }
  .t-push { background: color-mix(in srgb, var(--info, #2563eb) 14%, transparent); color: var(--info, #1d4ed8); }
  .t-lin { background: color-mix(in srgb, var(--chart-4, #7c3aed) 14%, transparent); color: var(--chart-4, #6d28d9); }
  .t-upd { background: color-mix(in srgb, var(--success, #16a34a) 14%, transparent); color: var(--success, #15803d); }
  .t-clean { background: color-mix(in srgb, var(--warning, #d97706) 15%, transparent); color: var(--warning, #b45309); }

  .res-card {
    background: var(--card, #ffffff); border: 1px solid var(--border, #e5e7eb);
    border-radius: var(--radius, 10px); padding: 13px 14px;
    display: flex; flex-direction: column; gap: 6px;
  }
  .res-val { font-size: 17px; font-weight: 800; letter-spacing: -0.02em; color: var(--foreground, #111827); }
  .res-list { margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 3px; font-size: 11.5px; color: var(--muted-foreground, #6b7280); }
  .res-list li::before { content: "✓ "; color: var(--success, #16a34a); font-weight: 700; }

  .chip-row { display: flex; flex-wrap: wrap; gap: 6px; }
  .chip {
    display: inline-flex; align-items: center; gap: 5px; font-size: 11px; font-weight: 500;
    padding: 4px 9px; border-radius: 999px; background: var(--secondary, #f3f4f6);
    color: var(--foreground, #1f2937); border: 1px solid color-mix(in srgb, var(--border, #e5e7eb) 85%, transparent);
  }
  .dot { width: 6px; height: 6px; border-radius: 50%; background: var(--success, #16a34a); flex-shrink: 0; }
  .dot.live { background: var(--warning, #d97706); }

  .ram-strip { display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap; }
  .ram-steps { display: flex; align-items: center; gap: 7px; flex-wrap: wrap; font-size: 11.5px; font-weight: 600; }
  .step-pill {
    padding: 4px 9px; border-radius: 999px; background: var(--card, #ffffff);
    border: 1px solid color-mix(in srgb, var(--warning, #d97706) 35%, var(--border, #e5e7eb));
    color: var(--foreground, #111827);
  }

  @media (max-width: 560px) {
    .strip-6 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .grid-2 { grid-template-columns: 1fr; }
    .chart-row { grid-template-columns: 22px 1fr 60px; row-gap: 4px; }
    .hbar-track { grid-column: 2 / -1; }
  }
"""


def pill_class(status):
    s = str(status or '').lower()
    if s in ('ok', 'healthy', 'done', 'verified', 'read back', 'measured', 'clean'):
        return 'pill-ok'
    if s in ('warn', 'warning', 'action', 'active', 'items'):
        return 'pill-warn'
    if s in ('err', 'error', 'critical', 'fail', 'blocked'):
        return 'pill-err'
    return 'pill-info'


def tag_class(kind):
    k = str(kind or '').lower()
    if k in ('push', 'backup', 'github'):
        return 't-push'
    if k in ('linear', 'sync', 'tracker', 'feedback'):
        return 't-lin'
    if k in ('update', 'upgrade', 'cli'):
        return 't-upd'
    return 't-clean'


def render_plan(d):
    disk = d.get('disk', {})
    ram = d.get('ram', {})
    surfaces = d.get('surfaces', [])
    reclaim_items = d.get('reclaim_items', [])
    other_actions = d.get('other_actions', [])
    protected = d.get('protected', [])

    cap_gib = max(1.0, float(disk.get('capacity_gib', 228)))
    now_free = float(disk.get('now_free_gib', 0))
    safe_free = float(disk.get('after_safe_gib', now_free))
    deep_free = float(disk.get('after_deep_gib', safe_free))

    now_free_pct = clamp_pct(now_free / cap_gib * 100)
    now_used_pct = clamp_pct(100 - now_free_pct)
    safe_gain_pct = clamp_pct(max(0, safe_free - now_free) / cap_gib * 100)
    safe_used_pct = clamp_pct(100 - now_free_pct - safe_gain_pct)
    deep_extra_pct = clamp_pct(max(0, deep_free - safe_free) / cap_gib * 100)
    deep_used_pct = clamp_pct(100 - now_free_pct - safe_gain_pct - deep_extra_pct)

    ram_segs = ram.get('segments', [])
    seg_html = ''.join(
        f'<div class="seg {esc(s.get("cls", "seg-sys"))}" style="width: {clamp_pct(s.get("pct", 0)):.1f}%"></div>'
        for s in ram_segs
    )
    ram_leg = ''.join(
        f'<span class="leg-item"><span class="swatch {esc(s.get("cls", "seg-sys"))}"></span>{esc(s.get("label", ""))}</span>'
        for s in ram_segs
    )

    surf_html = ''
    if surfaces:
        tiles = []
        for s in surfaces:
            tiles.append(f"""
              <div class="s-tile">
                <div class="s-top">
                  <div class="s-name">{esc(s.get('name'))}</div>
                  <span class="pill {pill_class(s.get('status_kind', s.get('status')))}">{esc(s.get('status'))}</span>
                </div>
                <div class="s-val">{esc(s.get('value'))}</div>
                <div class="s-sub">{esc(s.get('sub'))}</div>
              </div>
            """)
        surf_html = f'<div class="strip-6">{"".join(tiles)}</div>'

    max_gb = max([float(x.get('gb', 0)) for x in reclaim_items] + [0.1])
    chart_rows = []
    for item in reclaim_items:
        gb = float(item.get('gb', 0))
        width_pct = max(4.0, min(100.0, gb / max_gb * 100.0))
        is_opt = str(item.get('tier', 'safe')).lower() == 'optional'
        num_cls = 'num opt' if is_opt else 'num'
        fill_cls = 'hbar-fill seg-deep' if is_opt else 'hbar-fill seg-gain'
        size_lbl = item.get('size_label') or (f'+{gb:.1f} GB' if is_opt else f'{gb:.1f} GB')
        chart_rows.append(f"""
          <div class="chart-row">
            <div class="{num_cls}">{esc(item.get('number'))}</div>
            <div>
              <div class="c-name">{esc(item.get('title'))}</div>
              <div class="c-sub">{esc(item.get('sub'))}</div>
            </div>
            <div class="hbar-track"><div class="{fill_cls}" style="width: {width_pct:.1f}%"></div></div>
            <div class="c-size">{esc(size_lbl)}</div>
          </div>
        """)

    other_cards = []
    for act in other_actions:
        other_cards.append(f"""
          <div class="mini-card">
            <div class="num">{esc(act.get('number'))}</div>
            <div>
              <span class="tag-sm {tag_class(act.get('tag'))}">{esc(act.get('tag'))}</span>
              <div class="c-name">{esc(act.get('title'))}</div>
              <div class="c-sub">{esc(act.get('sub'))}</div>
            </div>
          </div>
        """)

    chips = []
    for p in protected:
        if isinstance(p, dict):
            dot = 'dot live' if p.get('live') else 'dot'
            label = p.get('label', '')
        else:
            dot = 'dot'
            label = str(p)
        chips.append(f'<span class="chip"><span class="{dot}"></span>{esc(label)}</span>')

    deep_bar_html = ''
    if deep_free > safe_free + 0.05:
        deep_bar_html = f"""
        <div class="bar-item">
          <div class="bar-lbl"><span>With optional deep clean</span><strong>~{deep_free:.0f} GiB free ({esc(disk.get('deep_gain_label', ''))})</strong></div>
          <div class="track">
            <div class="seg seg-used" style="width: {deep_used_pct:.1f}%"></div>
            <div class="seg seg-deep" style="width: {deep_extra_pct:.1f}%"></div>
            <div class="seg seg-gain" style="width: {safe_gain_pct:.1f}%"></div>
            <div class="seg seg-free" style="width: {now_free_pct:.1f}%"></div>
          </div>
        </div>
        """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(d.get('title', 'Sweep Plan'))}</title>
<style>{COMMON_CSS}</style>
</head>
<body>
<div class="wrap">
  <div class="hero-grid">
    <div class="card">
      <div class="card-head">
        <div class="card-title">{esc(disk.get('title', 'Mac SSD Space Recovery'))}</div>
        <span class="pill pill-ok">{esc(disk.get('badge', ''))}</span>
      </div>
      <div class="ba-row">
        <span class="ba-old">{now_free:.0f} GiB</span>
        <span class="ba-arrow">→</span>
        <span class="ba-new">{esc(disk.get('target_label', f'~{deep_free:.0f} GiB'))}</span>
        <span class="ba-unit">free / {cap_gib:.0f} GiB</span>
      </div>
      <div class="bar-group">
        <div class="bar-item">
          <div class="bar-lbl"><span>Right now</span><strong>{now_free:.1f} GiB free ({now_free_pct:.0f}%)</strong></div>
          <div class="track">
            <div class="seg seg-used" style="width: {now_used_pct:.1f}%"></div>
            <div class="seg seg-free" style="width: {now_free_pct:.1f}%"></div>
          </div>
        </div>
        <div class="bar-item">
          <div class="bar-lbl"><span>After safe clean</span><strong>~{safe_free:.0f} GiB free ({esc(disk.get('safe_gain_label', ''))})</strong></div>
          <div class="track">
            <div class="seg seg-used" style="width: {safe_used_pct:.1f}%"></div>
            <div class="seg seg-gain" style="width: {safe_gain_pct:.1f}%"></div>
            <div class="seg seg-free" style="width: {now_free_pct:.1f}%"></div>
          </div>
        </div>
        {deep_bar_html}
      </div>
      <div class="legend">
        <span class="leg-item"><span class="swatch seg-free"></span>Current free</span>
        <span class="leg-item"><span class="swatch seg-gain"></span>Safe clean</span>
        {('<span class="leg-item"><span class="swatch seg-deep"></span>Optional deep</span>' if deep_bar_html else '')}
      </div>
    </div>

    <div class="card">
      <div class="card-head">
        <div class="card-title">{esc(ram.get('title', 'Mac RAM Reality'))}</div>
        <span class="pill {pill_class(ram.get('badge_kind', 'warn'))}">{esc(ram.get('badge', ''))}</span>
      </div>
      <div class="ba-row">
        <span class="ba-old">{esc(ram.get('auto_label', 'Auto: +0 MB'))}</span>
        <span class="ba-arrow">→</span>
        <span class="ba-new warn">{esc(ram.get('refresh_label', '+1.5–2.5 GB'))}</span>
        <span class="ba-unit">{esc(ram.get('refresh_unit', 'after app refresh'))}</span>
      </div>
      <div class="bar-group">
        <div class="bar-item">
          <div class="bar-lbl"><span>{esc(ram.get('bar_left', 'Current RAM usage'))}</span><strong>{esc(ram.get('bar_right', ''))}</strong></div>
          <div class="track">{seg_html}</div>
        </div>
      </div>
      <div class="legend">{ram_leg}</div>
      <div class="callout"><strong>Honest RAM note:</strong> {esc(ram.get('callout', ''))}</div>
    </div>
  </div>

  {surf_html}

  {f'''<div class="card">
    <div class="sec-head">
      <div class="sec-title">{esc(d.get('reclaim_heading', 'Where Reclaimed Space Comes From'))}</div>
      <div class="sec-meta">{esc(d.get('reclaim_meta', 'Exact measured sizes · Zero logins touched'))}</div>
    </div>
    <div class="chart-rows">{''.join(chart_rows)}</div>
  </div>''' if chart_rows else ''}

  {f'''<div class="card">
    <div class="sec-head">
      <div class="sec-title">{esc(d.get('other_heading', 'GitHub Backups, Trackers & Updates'))}</div>
      <div class="sec-meta">{esc(d.get('other_meta', ''))}</div>
    </div>
    <div class="grid-2">{''.join(other_cards)}</div>
  </div>''' if other_cards else ''}

  {f'''<div class="card" style="padding: 12px 16px; gap: 8px;">
    <div class="sec-head">
      <div class="sec-title">100% Protected &amp; Untouched</div>
      <div class="sec-meta">Zero private data deleted</div>
    </div>
    <div class="chip-row">{''.join(chips)}</div>
  </div>''' if chips else ''}
</div>
</body>
</html>"""


def render_results(d):
    gain = d.get('gain', {})
    verdict = d.get('verdict', {})
    ssd = d.get('ssd_bar', {})
    outcomes = d.get('outcomes', [])
    ram_steps = d.get('ram_next_steps', [])

    cap = max(1.0, float(ssd.get('capacity_gib', 228)))
    b_free = float(ssd.get('before_free_gib', 0))
    a_free = float(ssd.get('after_free_gib', b_free))
    b_free_pct = clamp_pct(b_free / cap * 100)
    b_used_pct = clamp_pct(100 - b_free_pct)
    gain_pct = clamp_pct(max(0, a_free - b_free) / cap * 100)
    a_used_pct = clamp_pct(100 - b_free_pct - gain_pct)

    out_cards = []
    for o in outcomes:
        lis = ''.join(f'<li>{esc(x)}</li>' for x in o.get('items', []))
        out_cards.append(f"""
          <div class="res-card">
            <div class="card-head">
              <div class="card-title">{esc(o.get('title'))}</div>
              <span class="pill {pill_class(o.get('badge_kind', 'ok'))}">{esc(o.get('badge', 'Done'))}</span>
            </div>
            <div class="res-val">{esc(o.get('value'))}</div>
            <ul class="res-list">{lis}</ul>
          </div>
        """)

    ram_html = ''
    if ram_steps:
        step_pills = '<span>→</span>'.join(f'<span class="step-pill">{esc(s)}</span>' for s in ram_steps)
        ram_html = f"""
        <div class="card warn-tint" style="padding: 12px 15px;">
          <div class="ram-strip">
            <div class="sec-title" style="color: var(--warning, #b45309);">{esc(d.get('ram_next_title', 'Next step for extra RAM'))}</div>
            <div class="ram-steps">{step_pills}</div>
          </div>
        </div>
        """

    v_kind = str(verdict.get('kind', 'ok')).lower()
    v_card_cls = 'card warn-tint' if v_kind == 'warn' else 'card ok-tint'
    v_num_cls = 'ba-new warn' if v_kind == 'warn' else 'ba-new'

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(d.get('title', 'Sweep Completed'))}</title>
<style>{COMMON_CSS}</style>
</head>
<body>
<div class="wrap">
  <div class="hero-grid">
    <div class="card ok-tint">
      <div class="card-head">
        <div class="sec-title">{esc(gain.get('label', 'Verified Mac SSD Gain'))}</div>
        <span class="pill pill-ok">{esc(gain.get('badge', 'Done'))}</span>
      </div>
      <div class="ba-row">
        <span class="ba-new">{esc(gain.get('headline', '+0 GB'))}</span>
        <span class="ba-unit">{esc(gain.get('unit', ''))}</span>
      </div>
      <div class="c-sub">{esc(gain.get('sub', ''))}</div>
    </div>

    <div class="{v_card_cls}">
      <div class="card-head">
        <div class="sec-title">{esc(verdict.get('label', 'Bedtime Verdict'))}</div>
        <span class="pill {pill_class(v_kind)}">{esc(verdict.get('badge', 'Ready'))}</span>
      </div>
      <div class="ba-row">
        <span class="{v_num_cls}" style="font-size: 20px;">{esc(verdict.get('headline', 'Ready to sleep'))}</span>
      </div>
      <div class="c-sub">{esc(verdict.get('sub', ''))}</div>
    </div>
  </div>

  <div class="card">
    <div class="card-head">
      <div class="sec-title">{esc(ssd.get('title', 'MacBook SSD — Measured Before vs. After (df / statvfs)'))}</div>
      <span class="pill pill-info">{cap:.0f} GiB Total</span>
    </div>
    <div class="bar-group">
      <div class="bar-item">
        <div class="bar-lbl"><span>{esc(ssd.get('before_label', 'Before'))}</span><strong>{b_free:.1f} GiB free ({b_used_pct:.0f}% used)</strong></div>
        <div class="track">
          <div class="seg seg-used" style="width: {b_used_pct:.1f}%"></div>
          <div class="seg seg-free" style="width: {b_free_pct:.1f}%"></div>
        </div>
      </div>
      <div class="bar-item">
        <div class="bar-lbl"><span>{esc(ssd.get('after_label', 'After'))}</span><strong>{a_free:.1f} GiB free ({a_used_pct:.0f}% used) · +{max(0, a_free - b_free):.1f} GiB</strong></div>
        <div class="track">
          <div class="seg seg-used" style="width: {a_used_pct:.1f}%"></div>
          <div class="seg seg-gain" style="width: {gain_pct:.1f}%"></div>
          <div class="seg seg-free" style="width: {b_free_pct:.1f}%"></div>
        </div>
      </div>
    </div>
  </div>

  <div class="grid-2">{''.join(out_cards)}</div>

  {ram_html}
</div>
</body>
</html>"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', required=True, help='JSON input data file')
    parser.add_argument('--mode', choices=['plan', 'results'], required=True)
    parser.add_argument('--output', required=True, help='Output HTML path')
    args = parser.parse_args()

    data = json.loads(pathlib.Path(args.input).read_text(encoding='utf-8'))
    out_html = render_plan(data) if args.mode == 'plan' else render_results(data)
    out_path = pathlib.Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(out_html, encoding='utf-8')
    print(f'Wrote {out_path} ({len(out_html)} bytes)')


if __name__ == '__main__':
    main()
