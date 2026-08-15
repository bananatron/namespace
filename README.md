# namespace

A terminal and a 1984 Macintosh agreed to share one stylesheet.

![namespace](docs/images/hero.png)

One CSS file, no build step, no JavaScript, two colors and a lot of dither.

## Install

Drop `namespace.css` next to your HTML and link it.

```html
<link rel="stylesheet" href="namespace.css">
```

That is the whole install.

Open `index.html` to see every component on one page.

## Windows

A window is a box that admits it is a window.

The original Mac left its corner boxes empty and expected you to know, so these carry the marks people read now.

Close is an X, minimise is a bar, zoom is a square, and close is the only one you have to ship.

The window behind keeps its frame and loses everything that says it has the floor: its stripes, its shadow, the marks inside its controls, and half its ink.

It keeps its layout while it does that, so nothing shifts when it comes forward.

Stack two of them in an `ns-deck` and you have a desktop.

![windows](docs/images/windows.png)

```html
<div class="ns-window">
  <div class="ns-window__bar">
    <button class="ns-window__close" aria-label="Close"></button>
    <span class="ns-window__title">Macintosh HD</span>
    <button class="ns-window__shade" aria-label="Minimise"></button>
    <button class="ns-window__zoom" aria-label="Zoom"></button>
  </div>
  <div class="ns-window__body">...</div>
  <div class="ns-window__footer"><span>3 items</span><span>18.4 MB free</span></div>
</div>
```

```html
<div class="ns-deck">
  <div class="ns-window is-inactive">...</div>
  <div class="ns-window">...</div>
</div>
```

The window behind comes first. Each one after it steps down and across by `--ns-deck-step`.

## Sub-navs and drop-downs

A window can carry a strip under its title bar. It is optional, and a window without one is still a window.

It is the same component as the menu bar across the top of a page, so there is one strip to learn and not two.

Everything it draws comes out of four tokens, which you can set on one strip or on all of them at once.

```html
<div class="ns-window">
  <div class="ns-window__bar">...</div>

  <nav class="ns-menubar">
    <div class="ns-dropdown">
      <button class="ns-menubar__item" aria-haspopup="true">File</button>
      <div class="ns-menu">
        <a class="ns-menu__item" href="#">New Window <span>&#8984;N</span></a>
        <a class="ns-menu__item" href="#">Open <span>&#8984;O</span></a>
      </div>
    </div>
    <a class="ns-menubar__item" href="#">Edit</a>
    <span class="ns-menubar__gap"></span>
    <span class="ns-menubar__item is-static">4:02 PM</span>
  </nav>

  <div class="ns-window__body">...</div>
</div>
```

An item is the same box whether you write it as a span, a link or a button.

`ns-dropdown` is the drop-down itself, and it is core, not a demo. Hover it, tab into it, or put `is-open` on it from your own code. All three open the menu and none of them need JavaScript.

Add `is-end` and it hangs off the right edge instead.

```css
.ns-menubar {
  --ns-nav-height: 22px;
  --ns-nav-size: var(--ns-text-sm);
  --ns-nav-pad: 8px;
  --ns-nav-bg: var(--ns-paper);
  --ns-nav-ink: var(--ns-ink);
}
```

Highlight is those last two colours, swapped, so a strip you invert inverts its highlight with it and you change nothing else.

The variants are those tokens with names: `is-inverted`, `is-quiet`, `is-tall`, `is-compact`, `is-roomy`, `is-boxed`, `is-center`, `is-end`.

## Buttons

Buttons are rectangles that agreed to be pressed.

Every variant is the same box, so a primary button is a colour change and nothing else.

Nothing grows a ring, nothing gains a pixel, and a row of buttons never steps up and down.

Disabled text is dithered, never faded.

![buttons](docs/images/buttons.png)

```html
<button class="ns-button">Cancel</button>
<button class="ns-button is-primary">OK</button>
<button class="ns-button is-danger">Erase Disk</button>
<button class="ns-button is-disabled">Unavailable</button>
```

## Forms

Labels speak in prompts, because half of this library still thinks it is a terminal.

Checked boxes get an X instead of a tick, which is the part everybody remembers.

Hints are comments.

![forms](docs/images/forms.png)

```html
<div class="ns-field">
  <label for="name">Name</label>
  <input id="name" type="text">
  <p class="ns-hint">first and last is fine</p>
</div>
```

## Tables and rows

Data sits on hairlines and nothing else.

A selected row goes fully black, because selection here is inversion.

![tables](docs/images/tables.png)

## Stats and activity

Numbers get big, labels get small, and the grid counts your days in four shades of dot.

![stats](docs/images/stats.png)

## Alerts, flashes and progress

An alert is a heavy border, a circle and a sentence you did not want.

The barber pole means the machine is thinking and refuses to say for how long.

![feedback](docs/images/feedback.png)

## Menus

Menus fall out of an inverted title and stay square the whole way down.

Anything you cannot pick is painted with a 50% pattern instead of grey text.

The strip below the menu is the same strip four times over, with different tokens each time.

![menus](docs/images/menus.png)

## Tags, badges and keys

Tags carry a hash, badges carry a pip, keys carry a shadow.

All three are the same height, the same size and the same corner, so they never drift apart on a shared line.

The pip is drawn rather than typed. A bullet character hangs off the text baseline and lands a fraction low beside capitals, so this one is a box with a radius and it centres on the badge itself.

![tags](docs/images/tags.png)

## Tabs and empty states

Tabs sit on the panel like paper on paper.

Empty states are dashed and honest about it.

![tabs](docs/images/tabs.png)

## Scrollbars

No browser lets you style its own scrollbar everywhere, so namespace draws one instead.

Arrows at both ends, dithered track, square thumb.

![scroll](docs/images/scroll.png)

```html
<div class="ns-pane" style="height:186px">
  <div class="ns-scroll">...</div>
  <div class="ns-scrollbar">
    <div class="ns-scrollbar__arrow is-up"></div>
    <div class="ns-scrollbar__track"><div class="ns-scrollbar__thumb"></div></div>
    <div class="ns-scrollbar__arrow is-down"></div>
  </div>
</div>
```

## Dither, not grey

There is no grey in here.

Five patterns stand in for five values and every one of them is black on white.

![dither](docs/images/dither.png)

## Tokens

Everything is a custom property, so override the ones you disagree with.

```css
:root {
  --ns-ink: #000000;
  --ns-paper: #ffffff;
  --ns-danger: #8f2525;

  /* Two corners, not four. Controls curve, surfaces do not. */
  --ns-radius: 3px;
  --ns-radius-surface: 0px;

  /* Three heights. Everything clickable lands on one of them. */
  --ns-h-lg: 28px;
  --ns-h-md: 24px;
  --ns-h-sm: 20px;

  /* One base and one scale. Every font size in the file is a step on it. */
  --ns-size: 15px;
  --ns-text-base: 1rem;
  --ns-text-xs: calc(var(--ns-text-base) * 0.7);
  --ns-text-sm: calc(var(--ns-text-base) * 0.8);
  --ns-text-md: calc(var(--ns-text-base) * 0.9);
  --ns-text-lg: calc(var(--ns-text-base) * 1.2);
  --ns-text-xl: calc(var(--ns-text-base) * 1.45);
  --ns-text-2xl: calc(var(--ns-text-base) * 1.75);
  --ns-text-code: 0.9em;

  /* The menu strip, the badge pip and the step between stacked windows. */
  --ns-nav-height: 22px;
  --ns-nav-size: var(--ns-text-sm);
  --ns-nav-pad: 8px;
  --ns-nav-bg: var(--ns-paper);
  --ns-nav-ink: var(--ns-ink);
  --ns-pip: 6px;
  --ns-deck-step: 24px;

  --ns-shadow: 2px 2px 0 var(--ns-ink);
  --ns-font-ui: "ChicagoFLF", "Chicago", "Geneva", monospace;
  --ns-font-mono: "IBM Plex Mono", ui-monospace, monospace;
}
```

Change `--ns-ink` and the whole system follows it.

Change `--ns-h-lg` and every button, input and select grows together.

Change `--ns-size` or `--ns-text-base` and every heading, label, chip and menu moves with it, because no rule in the file states a font size any other way. `--ns-text-code` is the one exception and it is relative on purpose: code set inside a sentence has to match the line it sits on.

The heading stack asks for Chicago first and falls back to whatever mono you already have, so nothing is downloaded on your behalf.

## The rules

Two colors, and dither for everything between them.

One radius for controls, none for surfaces.

Three control heights, and one type scale that every font size in the file is a step on.

A state change is a colour change, so nothing resizes when you select it.

Shadows are hard, offset two pixels, never blurred.

Hover tints, press inverts.

Disabled is dithered, not faded.

Labels are prompts, hints are comments, tags are hashes.

## Class list

| Group | Classes |
| --- | --- |
| Chrome | `ns-menubar`, `ns-menubar__item`, `ns-menubar__gap`, `ns-menubar__mark`, `ns-window`, `ns-window__bar`, `ns-window__title`, `ns-window__close`, `ns-window__zoom`, `ns-window__shade`, `ns-window__body`, `ns-window__footer`, `ns-deck`, `is-inactive` |
| Strips | `is-inverted`, `is-quiet`, `is-tall`, `is-compact`, `is-roomy`, `is-boxed`, `is-center`, `is-end`, `is-static` |
| Surfaces | `ns-box`, `ns-group`, `ns-desktop`, `ns-dither-12`, `ns-dither-25`, `ns-dither-50`, `ns-dither-75` |
| Buttons | `ns-button`, `ns-button-group`, `ns-actions`, `is-primary`, `is-danger`, `is-link`, `is-small`, `is-tiny`, `is-square`, `is-block`, `is-disabled` |
| Forms | `ns-field`, `ns-label`, `ns-input`, `ns-select`, `ns-checkbox`, `ns-radio`, `ns-range`, `ns-choice`, `ns-hint`, `is-invalid` |
| Data | `ns-table`, `ns-num`, `ns-row`, `ns-row__body`, `ns-row__title`, `ns-row__meta`, `ns-stats`, `ns-stat`, `ns-grid`, `ns-meter` |
| Feedback | `ns-alert`, `ns-flash`, `ns-progress`, `is-indeterminate` |
| Menus | `ns-menu`, `ns-menu__item`, `ns-menu__sep`, `ns-dropdown`, `is-open`, `is-end` |
| Bits | `ns-tag`, `ns-badge`, `ns-kbd`, `ns-eyebrow`, `ns-terminal`, `ns-cursor`, `ns-details`, `ns-empty`, `ns-tabs`, `ns-tab`, `ns-tab-panel` |
| Scrolling | `ns-pane`, `ns-scroll`, `ns-scrollbar`, `ns-scrollbar__arrow`, `ns-scrollbar__track`, `ns-scrollbar__thumb` |
| Layout | `ns-page`, `ns-stack`, `ns-inline`, `ns-split`, `ns-small`, `ns-dim`, `ns-dimmed`, `ns-pixel`, `ns-clip` |

## Browsers

Anything from the last five years renders this correctly.

Native scrollbar styling only lands where the browser still draws classic scrollbars, which is why `ns-scrollbar` exists.

Motion respects `prefers-reduced-motion`, so the barber pole holds still when you ask it to.

## Screenshots

Every image above is generated, not drawn by hand.

```
python3 docs/build_shots.py            # writes the pages in docs/shots
python3 docs/build_shots.py --shoot    # writes them, then photographs them
```

Shooting needs a Chrome on `PATH` and nothing else. Each page reports its own height, so every image comes out at two times pixel density and cropped to its contents.

## License

MIT. Take it.
