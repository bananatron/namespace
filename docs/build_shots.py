#!/usr/bin/env python3
"""Writes one small HTML page per component group, used only to take README shots."""

import os
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "shots")

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{name}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../namespace.css">
<style>
  html {{ background: transparent; }}
  body {{
    margin: 0;
    padding: 22px 22px 44px;
    background-color: var(--ns-paper);
    background-image: var(--ns-dither-50);
  }}
  .sheet {{
    padding: 22px 24px;
    border: 1px solid var(--ns-ink);
    background: var(--ns-paper);
    box-shadow: 3px 3px 0 var(--ns-ink);
  }}
  .sheet > h3 {{ margin-top: 0; }}
  .bare {{ padding: 0; border: 0; background: none; box-shadow: none; }}
  .cols {{ display: grid; grid-template-columns: 1fr 1fr; gap: 22px; align-items: start; }}
</style>
</head>
<body>
{body}
</body>
</html>
"""

SHOTS = {}

SHOTS["hero"] = """
<div class="sheet bare">
  <div class="ns-window">
    <div class="ns-window__bar">
      <button class="ns-window__close" aria-label="Close"></button>
      <span class="ns-window__title">namespace</span>
      <button class="ns-window__zoom" aria-label="Zoom"></button>
    </div>
    <nav class="ns-menubar" style="border-top:0">
      <span class="ns-menubar__item ns-menubar__mark">&#9632;</span>
      <span class="ns-menubar__item is-open">File</span>
      <span class="ns-menubar__item">Edit</span>
      <span class="ns-menubar__item">View</span>
      <span class="ns-menubar__gap"></span>
      <span class="ns-menubar__item">1 bit</span>
    </nav>
    <div class="ns-terminal">
      <p>a component library for people who miss both.</p>
      <p>the terminal, and the beige box it ran on.</p>
      <p class="is-out"><span class="ns-cursor">_</span></p>
    </div>
    <div style="padding:0 16px 16px">
      <div class="ns-actions">
        <button class="ns-button">Cancel</button>
        <button class="ns-button is-primary">Install</button>
        <span class="ns-badge is-live">no build</span>
        <span class="ns-tag">1bit</span>
        <kbd>&#8984;</kbd><kbd>N</kbd>
      </div>
    </div>
    <div class="ns-window__footer"><span>12 components</span><span>one file</span></div>
  </div>
</div>
"""

SHOTS["windows"] = """
<div class="sheet bare">
  <div class="ns-window" style="margin-bottom:22px">
    <div class="ns-window__bar">
      <button class="ns-window__close" aria-label="Close"></button>
      <span class="ns-window__title">Macintosh HD</span>
      <button class="ns-window__shade" aria-label="Minimise"></button>
      <button class="ns-window__zoom" aria-label="Zoom"></button>
    </div>
    <div class="ns-window__body">
      <p style="margin:0">Close is an X, minimise is a bar, zoom is a square.</p>
    </div>
    <div class="ns-window__footer"><span>3 items</span><span>18.4 MB free</span></div>
  </div>

  <div class="ns-window" style="margin-bottom:22px">
    <div class="ns-window__bar">
      <button class="ns-window__close" aria-label="Close"></button>
      <span class="ns-window__title">Just the one</span>
    </div>
    <div class="ns-window__body">
      <p style="margin:0">Close is the only control anybody needs, so the other two are optional.</p>
    </div>
  </div>

  <div class="ns-window is-inactive">
    <div class="ns-window__bar">
      <button class="ns-window__close" aria-label="Close"></button>
      <span class="ns-window__title">Behind</span>
      <button class="ns-window__zoom" aria-label="Zoom"></button>
    </div>
    <div class="ns-window__body">
      <p style="margin:0">The window behind drops its stripes, its controls and its shadow.</p>
    </div>
  </div>
</div>
"""

SHOTS["buttons"] = """
<div class="sheet">
  <div class="ns-actions" style="margin-bottom:18px">
    <button class="ns-button">Cancel</button>
    <button class="ns-button is-primary">OK</button>
    <button class="ns-button is-danger">Erase Disk</button>
    <button class="ns-button is-disabled">Unavailable</button>
  </div>
  <div class="ns-actions" style="margin-bottom:18px">
    <button class="ns-button is-small">Small</button>
    <button class="ns-button is-tiny">Tiny</button>
    <button class="ns-button is-square">Square</button>
    <button class="ns-button is-link">a plain link</button>
  </div>
  <div class="ns-button-group">
    <button class="ns-button is-active">Day</button>
    <button class="ns-button">Week</button>
    <button class="ns-button">Month</button>
  </div>
</div>
"""

SHOTS["forms"] = """
<div class="sheet">
  <div class="cols">
    <div>
      <div class="ns-field">
        <label for="a">Name</label>
        <input id="a" type="text" value="Grace Hopper">
      </div>
      <div class="ns-field is-invalid">
        <label for="b">Address</label>
        <input id="b" type="email" value="not-an-email">
        <p class="ns-hint">that is not an address</p>
      </div>
      <div class="ns-field">
        <label for="c">Disk</label>
        <select id="c"><option>Macintosh HD</option></select>
      </div>
      <div class="ns-field" style="margin-bottom:0">
        <label for="d">Volume</label>
        <input id="d" type="range" value="60">
      </div>
    </div>
    <div>
      <div class="ns-field">
        <label for="e">Notes</label>
        <textarea id="e" style="min-height:5rem">Backed up Tuesday.</textarea>
      </div>
      <div class="ns-field" style="margin-bottom:0">
        <label>Options</label>
        <div class="ns-choice"><input class="ns-checkbox" type="checkbox" id="f" checked><label for="f">Verify backups</label></div>
        <div class="ns-choice"><input class="ns-checkbox" type="checkbox" id="g"><label for="g">Play sound</label></div>
        <div class="ns-choice"><input class="ns-radio" type="radio" name="n" id="h" checked><label for="h">Every hour</label></div>
        <div class="ns-choice"><input class="ns-radio" type="radio" name="n" id="i"><label for="i">Every day</label></div>
      </div>
    </div>
  </div>
</div>
"""

SHOTS["tables"] = """
<div class="sheet">
  <table class="ns-table" style="margin-bottom:18px">
    <thead><tr><th>Name</th><th>Kind</th><th class="ns-num">Size</th><th>Modified</th></tr></thead>
    <tbody>
      <tr><td>notes.txt</td><td>document</td><td class="ns-num">4 K</td><td>1991/03/12</td></tr>
      <tr class="is-selected"><td>ledger.dat</td><td>data</td><td class="ns-num">96 K</td><td>1991/03/14</td></tr>
      <tr><td>readme</td><td>text</td><td class="ns-num">1 K</td><td>1991/02/28</td></tr>
    </tbody>
  </table>

  <a class="ns-row" href="#">
    <input class="ns-checkbox" type="checkbox" aria-label="done">
    <span class="ns-row__body">
      <span class="ns-row__title">Rebuild the desktop file</span>
      <span class="ns-row__meta">due today</span>
    </span>
    <span class="ns-tag">chores</span>
  </a>
  <a class="ns-row is-done" href="#">
    <input class="ns-checkbox" type="checkbox" checked aria-label="done">
    <span class="ns-row__body">
      <span class="ns-row__title">Zap the parameter RAM</span>
      <span class="ns-row__meta">done 09:12</span>
    </span>
    <span class="ns-tag">chores</span>
  </a>
</div>
"""

SHOTS["stats"] = """
<div class="sheet">
  <div class="ns-stats" style="margin-bottom:18px">
    <div class="ns-stat is-inverted"><span class="ns-eyebrow">Today</span><strong>14</strong></div>
    <div class="ns-stat"><span class="ns-eyebrow">Week</span><strong>63</strong></div>
    <div class="ns-stat"><span class="ns-eyebrow">Streak</span><strong>9</strong></div>
  </div>
  <span class="ns-eyebrow" style="margin-bottom:8px">Activity</span>
  <div class="ns-grid" id="grid" style="margin-bottom:18px"></div>
  <div class="ns-meter"><div style="width:64%"></div></div>
</div>
<script>
  var g = document.getElementById('grid'), s = 7;
  for (var i = 0; i < 126; i++) {
    s = (s * 31 + 17) % 101;
    var lvl = s < 42 ? 0 : s < 62 ? 1 : s < 79 ? 2 : s < 92 ? 3 : 4;
    g.insertAdjacentHTML('beforeend', '<i class="lvl-' + lvl + '"></i>');
  }
</script>
"""

SHOTS["feedback"] = """
<div class="sheet bare">
  <div class="ns-alert" style="max-width:none;margin-bottom:22px">
    <div class="ns-alert__icon">!</div>
    <div class="ns-alert__body">
      <p>The disk is full and cannot be written to.</p>
      <div class="ns-actions is-end">
        <button class="ns-button">Later</button>
        <button class="ns-button is-primary">OK</button>
      </div>
    </div>
  </div>
  <div class="ns-flash is-notice" style="margin-bottom:14px">Saved to Macintosh HD.</div>
  <div class="ns-flash is-error" style="margin-bottom:22px">Could not reach the server.</div>
  <div class="ns-progress is-indeterminate" style="margin-bottom:12px"><div class="ns-progress__bar"></div></div>
  <div class="ns-progress"><div class="ns-progress__bar" style="width:42%"></div></div>
</div>
"""

SHOTS["menus"] = """
<div class="sheet bare">
  <nav class="ns-menubar" style="border:1px solid var(--ns-ink);margin-bottom:0">
    <span class="ns-menubar__item ns-menubar__mark">&#9632;</span>
    <span class="ns-menubar__item is-open">File</span>
    <span class="ns-menubar__item">Edit</span>
    <span class="ns-menubar__item">View</span>
    <span class="ns-menubar__item">Special</span>
    <span class="ns-menubar__gap"></span>
    <span class="ns-menubar__item">4:02 PM</span>
  </nav>
  <div class="ns-menu" style="width:15rem;margin-left:26px">
    <span class="ns-menu__item">New Window <span>&#8984;N</span></span>
    <span class="ns-menu__item">Open <span>&#8984;O</span></span>
    <div class="ns-menu__sep"></div>
    <span class="ns-menu__item is-disabled">Print <span>&#8984;P</span></span>
    <span class="ns-menu__item">Get Info <span>&#8984;I</span></span>
    <div class="ns-menu__sep"></div>
    <span class="ns-menu__item">Quit <span>&#8984;Q</span></span>
  </div>
</div>
"""

SHOTS["tags"] = """
<div class="sheet">
  <div class="ns-inline" style="margin-bottom:18px">
    <span class="ns-tag">inbox</span>
    <span class="ns-tag">chores</span>
    <span class="ns-tag is-solid">urgent</span>
  </div>
  <div class="ns-inline" style="margin-bottom:18px">
    <span class="ns-badge is-live">running</span>
    <span class="ns-badge">draft</span>
    <span class="ns-badge is-quiet">archived</span>
  </div>
  <div class="ns-inline">
    <kbd>&#8984;</kbd><kbd>Shift</kbd><kbd>3</kbd>
    <span class="ns-dim" style="font-size:var(--ns-text-md)">takes the picture</span>
  </div>
</div>
"""

SHOTS["dither"] = """
<div class="sheet">
  <span class="ns-eyebrow" style="margin-bottom:10px">Five greys, no grey</span>
  <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-bottom:20px">
    <div><div class="ns-dither-12" style="height:64px;border:1px solid var(--ns-ink)"></div><p class="ns-small" style="margin:5px 0 0">12%</p></div>
    <div><div class="ns-dither-25" style="height:64px;border:1px solid var(--ns-ink)"></div><p class="ns-small" style="margin:5px 0 0">25%</p></div>
    <div><div class="ns-dither-50" style="height:64px;border:1px solid var(--ns-ink)"></div><p class="ns-small" style="margin:5px 0 0">50%</p></div>
    <div><div class="ns-dither-75" style="height:64px;border:1px solid var(--ns-ink)"></div><p class="ns-small" style="margin:5px 0 0">75%</p></div>
    <div><div style="height:64px;border:1px solid var(--ns-ink);background:var(--ns-ink)"></div><p class="ns-small" style="margin:5px 0 0">100%</p></div>
  </div>
  <h2 style="margin-bottom:2px">Heading, Chicago first</h2>
  <p style="margin:0 0 6px">Body copy, mono always.</p>
  <p class="ns-hint" style="margin:0 0 6px">a comment about the copy</p>
  <p class="ns-dimmed" style="margin:0">unavailable text is dithered, not faded</p>
</div>
"""

SHOTS["tabs"] = """
<div class="sheet bare">
  <div style="margin-bottom:22px">
    <div class="ns-tabs">
      <span class="ns-tab is-active">General</span>
      <span class="ns-tab">Sharing</span>
      <span class="ns-tab">Memory</span>
    </div>
    <div class="ns-tab-panel">
      <p style="margin:0 0 10px">Tabs sit on the panel like paper on paper.</p>
      <details class="ns-details" open>
        <summary>Advanced</summary>
        <p class="ns-hint" style="margin-top:6px">these settings are rarely needed</p>
      </details>
    </div>
  </div>
  <div class="ns-empty"><strong>Nothing here yet</strong>Make one and it will appear.</div>
</div>
"""

SHOTS["scroll"] = """
<div class="sheet bare">
  <div class="ns-window">
    <div class="ns-window__bar">
      <button class="ns-window__close" aria-label="Close"></button>
      <span class="ns-window__title">console</span>
      <button class="ns-window__zoom" aria-label="Zoom"></button>
    </div>
    <div class="ns-pane" style="height:186px">
      <div class="ns-scroll">
        <div class="ns-terminal">
          <p>checking disk</p>
          <p>rebuilding index</p>
          <p>1,204 records</p>
          <p>verifying</p>
          <p>done in 0.4s</p>
          <p>checking disk</p>
          <p>rebuilding index</p>
          <p>1,204 records</p>
        </div>
      </div>
      <div class="ns-scrollbar">
        <div class="ns-scrollbar__arrow is-up"></div>
        <div class="ns-scrollbar__track"><div class="ns-scrollbar__thumb"></div></div>
        <div class="ns-scrollbar__arrow is-down"></div>
      </div>
    </div>
  </div>
</div>
"""


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, body in SHOTS.items():
        path = os.path.join(OUT, name + ".html")
        with open(path, "w") as fh:
            fh.write(PAGE.format(name=name, body=textwrap.dedent(body).strip()))
        print("wrote", path)


if __name__ == "__main__":
    main()
