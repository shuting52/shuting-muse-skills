# Liquid Glass UI components

Purpose, install, behaviour, API defaults and accessibility for all 12 components, from the upstream reference generated from `src/docs/content.ts` by `scripts/ai-files.ts`. Full demo source for each component is in the detail files at the end.

## Shared rules

- Install: `npx shadcn@latest add https://liquid-glass-interface.pages.dev/r/<name>.json` (name per component).
- Imports from `@/components/liquid-glass`, except `RangeSlider`/`Switch`/`Checkbox` from `@/components/liquid-glass/controls/<Name>`, `GlassSelect` from `@/components/liquid-glass/glass-select`, `GlassDropdownMenu` parts from `@/components/liquid-glass/glass-dropdown-menu`.
- UI SDK (`@ui-sdk/core` + `@ui-sdk/react`) provides behaviour for GlassButton, GlassTabs, GlassSelect, GlassDropdownMenu; RangeSlider, Switch, Checkbox need those plus `three`. Install adds exact versions built on — UI SDK is in beta, API may change; keep those versions.
- Clear glass bends what is behind it (needs imagery/colour/text behind to show); tinted glass takes your `bg-*` class and adds light/shadow. Glass components colour with `bg-*`/`text-*` classes; RangeSlider, Switch and Checkbox take a `color` prop instead. Icon-only controls need `aria-label`.

## GlassButton — press

Glass button: clear bends the page behind, tinted takes your background colour. Install `r/button.json`; https://liquid-glass-interface.pages.dev/docs/button

- Use: one action (CTA, toolbar, link-as-button); clear over imagery/colour. Not: async result on the button (GlassActionButton), choosing options (GlassTabs), every dense-form button.
- `<GlassButton>Get started</GlassButton>` · `<GlassButton material="tinted" className="bg-sky-500 text-white">Save</GlassButton>` · `<GlassButton asChild><Link href="/docs">Read the docs</Link></GlassButton>` — `asChild` puts glass on your single child (`<a>`, Next/TanStack `<Link>`), keeping its props/navigation. `border-*` becomes the rim; `rounded-*` sets corners (lens/rim/shadow follow, bend as deep as a pill).
- Promise from `onClick` = pending until it settles: ignores further presses, announced to screen readers.
- Clear glass repaints the backdrop: bg colours/gradients/images, `<img>`/`<video>` as cropped by `object-fit`, text, inline SVG, backdrop blur, in stacking order. Not painted: shadows, `::before`/`::after`, conic gradients. Cross-origin images need CORS headers or are left out.
- API: `material` `'clear'|'tinted'` (`'clear'`); `size` `'sm'|'md'|'lg'|'xl'` (`'md'`, 32/40/48/64 px); `icon`; `iconPosition` `'start'|'end'` (`'end'`); `tint` (`0.6`, clear only, 0–1); `asChild` (`false`); rest = button attributes incl. UI SDK `pendingAnnouncement`, `focusableWhenDisabled`.
- A11y: real `<button>`/your element; focus/Enter/Space usual; glass canvas `aria-hidden`, only label announced.

## GlassActionButton — merge

One async action; arrow droplet floats apart, melts into the body on press, stays. Install `r/action-button.json`; https://liquid-glass-interface.pages.dev/docs/action-button

- Use: one async commit whose result belongs on the button (Deploy, Publish, Add to cart, Subscribe); stays-done actions. Not: links/instant (GlassButton), toggling (GlassTabs), more than one per screen.
- Flow: idle → press (gooey bridge, melts in) → pending (`pendingLabel` + spinner until `onAction` promise settles) → success (`successLabel` + drawn check, stays merged unless `resetAfter`) → error (throws: splits off, `onActionError` gets error). Any `icon` element can be the droplet; spinner/check built in.
- API: `children` idle label/accessible name; `onAction` required `() => unknown` (return promise to stay pending); `onActionError`; `pendingLabel`/`successLabel` (default `children`); `resetAfter` ms (`0` stays merged); `icon` (default arrow); `material` (`'clear'`); `size` `'sm'|'md'|'lg'` (`'md'`, 32/40/48 px); rest = button attributes, not `onClick`.
- A11y: real button, Enter/Space; pending `aria-busy`; pending/done `aria-disabled` not `disabled` (focus stays); `role="status"` announces pending/success; reduced motion: no animation.

## GlassTabs — travel

Segmented control; selection travels as a glass lens. Install `r/tabs.json`; https://liquid-glass-interface.pages.dev/docs/tabs

- Use: switch view/range in place (Day/Week/Month, List/Grid), 2–5 short options. Not: page navigation (links), long lists (select).
- `<GlassTabs aria-label="Range" value={view} onValueChange={setView} options={[{value:'day',label:'Day'},{value:'week',label:'Week'}]} />` — options may carry `icon`. On change the highlight becomes clear glass bending labels it passes, settles as flat pill; press-hold opens lens in place, drag-release chooses.
- Own markup (Radix Tabs/radio group): `GlassLens` ships with it. Container `relative isolate`, `<GlassLens value={value} />` first child; options `role="radio"`/`role="tab"` (Radix as is); selected option contains `data-glass-highlight` element — its bg is lens colour, its corners lens corners; hide while moving: `[[data-glass-moving]_&]:opacity-0`.
- API: `options` `{value,label,icon?,aria-label?}[]`; `value` `string|null` controlled; `onValueChange`; `aria-label` required; `name` (form submission, hidden radio per option); `size` `'sm'|'md'|'lg'` (`'md'`, 28/32/40 px); `highlightClassName` (`'bg-white dark:bg-neutral-700'`); `GlassLens value` `string|number|null`; `GlassLens disabled` (`false`, highlight jumps).
- A11y: radiogroup, one tab stop, arrows move; icon-only options need `aria-label`; reduced motion: pill jumps.

## GlassBadge — flow

Small badge, text flowing through the lens; backdrop shows through blurred. Install `r/badge.json`; https://liquid-glass-interface.pages.dev/docs/badge

- Use: one short word on a card/tab (New, Beta, Live). Not: counts/status read at a glance (text moves), several per screen (one per view).
- Text is drawn beneath the glass; rim bends letters passing. Hovering its positioned parent speeds flow, only that badge's. Corner: `absolute -top-2 -right-2` in a `relative` parent; or inline next to a label (row `relative` for hover). Default width 64 px, widen with `w-*`. `bg-*` = glass, `text-*` = flowing text, `dotColor` = separator square — readable `text-*`, `dotColor` a shade away.
- API: `children` string, one short word; `dotColor` (default `currentColor`); `speed` (`0.4` loops/sec at rest); `tint` (`0.82` badge colour over backdrop; lower over colourful backdrop); `className` position/colour.
- A11y: announced once, not as loop; reduced motion: still, centred.

## GlassSlideToConfirm — drag

Drag glass thumb to end to run one deliberate action; early release springs back. Install `r/slide-to-confirm.json`; https://liquid-glass-interface.pages.dev/docs/slide-to-confirm

- Use: action a stray tap must not trigger (send money, pay, unlock, start shift); phone-first instead of confirm dialog. Not: easily undone (GlassButton), single-press async (GlassActionButton), must-read consequences (dialog).
- `<GlassSlideToConfirm pendingLabel="Sending" successLabel="Sent" errorLabel="Not sent, slide to retry" onConfirm={send}>Slide to send $240</GlassSlideToConfirm>` — return promise from `onConfirm`; fills container, width via parent/`className`.
- Flow: idle (frosted white thumb, instruction in track) → drag (thumb clear, bends fill/label, chevron stays in fill's text colour, round while held, speed stretches it, fill trails on thinning bridge, track/fill swell like membrane, rubber-band past end) → release below `threshold` springs back → pending (thumb at end, track ring, `pendingLabel` + spinner until promise settles) → success (glass takes fill colour, chevron bends into check beside `successLabel`; stays unless `resetAfter`, then track opens and thumb flies home) → error (track opens, thumb returns, `errorLabel` until next slide).
- `fillClassName`: `bg-*` fill, `text-*` label + thumb icon while clear. Rest thumb always frosted white/dark icon (flat white disc without WebGL2).
- API: `children` string instruction/accessible name; `onConfirm` required; `onConfirmError`; `pendingLabel`/`successLabel`/`errorLabel`; `threshold` (`0.9`); `resetAfter` ms (`0` stays); `hint` (`true`, nudges until touched, off reduced motion); `icon` (default chevron); `size` `'sm'|'md'|'lg'|'xl'` (`'md'`, 40/48/56/96 px); `fillClassName` (`'bg-[#3291FF] text-white'`); `disabled` (`false`); `className`.
- A11y: `role="slider"`, `aria-valuenow` tracks thumb; arrows tenths, PgUp/Dn quarters, Home return, End confirm, hold Space/Enter glides; `role="status"` announces states; pending/confirmed `aria-disabled`; success not colour alone; vertical scroll works on touch; reduced motion: states at once.

## GlassCard — hold

Frosted card; face blurs/tints backdrop so text stays readable, rim pulls backdrop towards centre. Install `r/card.json`; https://liquid-glass-interface.pages.dev/docs/card

- Use: small content over colour/imagery/motion (widget, now-playing, summary), 1–2 cards. Not: long text/forms (plain card), flat background, one clickable action (GlassButton).
- `<GlassCard className="w-64 p-5">…</GlassCard>`; `live` if something moves behind; clearer `blur={0} tint={0.3}`; coloured `material="tinted"` + `bg-*`. Without `live` repaints only on change, nothing at rest; `live` repaints every frame on screen — only for moving backdrop.
- Rim pulls backdrop towards centre 6.5% of viewport, fading over half the card. Face frost `blur` (default 5 px) under `tint` (default 0.7: 70% white light page, 70% black dark). 1.3 px white inner rim line; no colour split/light, soft drop shadow; stays still under pointer. Size/padding from classes; corners `rounded-[28px]` default, any `rounded-*`. Clear-glass text follows `data-glass-tone`.
- API: `children`; `material` (`'clear'`); `tint` (`0.7`, clear only); `blur` (`5` px, clear only, `0` sharp); `live` (`false`); `className`; rest = div attributes.
- A11y: plain div; name it `role="group"` + `aria-label` when it stands for one thing; glass canvas `aria-hidden`, only content read; moving backdrop should respect reduced motion.

## RangeSlider — slide

Glass thumb: small pill at rest, wide lens while held. Install `r/slider.json`; https://liquid-glass-interface.pages.dev/docs/slider

- Use: continuous range (volume, brightness, opacity). Not: exact typed numbers, confirming (GlassSlideToConfirm).
- `<RangeSlider label="Volume" value={volume} onChange={setVolume} />` — drag glass or press track; held pill swells clear, bends track/fill, squash/stretch with speed; released springs back. `color` = filled track (default kit blue); thumb white at rest, clear held.
- API: `value` (`50`); `onChange`; `min`/`max`/`step` (`0`/`100`/`1`); `label` (`'Volume'`, `''` hides); `name`; `showValue` (`true`); `size` `'sm'|'md'|'lg'|'xl'` (`'md'`, track 8/12/18/26 px); `startIcon`/`endIcon` `IconName|'none'` (`'none'`); `color` (`'#3291FF'`, hex/`rgb()`/named, not CSS variable); `theme` `'light'|'dark'` override; `restFrost` (`1` white pill, `0` clear; held always clear); `refraction` (`37`); `dispersion`/`rimIntensity`/`magnification` (`0.12`/`0.55`/`0`); `motionStretch`/`motionSmoothing` (`3`/`30`); `pressSpeed`/`pressBounce` (`16`/`0.4`).
- A11y: native range input (arrows/Home/End/PgUp/Dn, SR announces value); `label` names it; reduced motion: no springs.

## Switch — flip

Knob swells into clear lens crossing the track. Install `r/switch.json`; https://liquid-glass-interface.pages.dev/docs/switch

- Use: setting effective at once (Wi-Fi, notifications, dark mode). Not: saved-later form choice (Checkbox), >2 states (GlassTabs).
- `<Switch label="Notifications" description="Banners and sounds" checked={on} onChange={setOn} />` — tap or hold-drag knob. `color` = track while on (default blue), knob white. Without `onChange` keeps own state from `checked`.
- API: `checked` (`false`); `onChange`; `label` (`'Notifications'`, `''` alone); `description`; `name`; `labelSide` `'left'|'right'` (`'right'`); `size` `'sm'|'md'|'lg'` (`'md'`, track 22/28/36 px); `color` (`'#3291FF'`, not CSS variable); `theme`; `disabled` (`false`); `lensScale` (`1.55`); `refraction`/`knobBounce` (`26`/`0.3`).
- A11y: `button role="switch"`, `aria-checked`, Space/Enter; real `<label>` tied; reduced motion: knob jumps.

## Checkbox — tick

Clear glass cap always over box and mark, at rest too. Install `r/checkbox.json`; https://liquid-glass-interface.pages.dev/docs/checkbox

- Use: any number in list/form; agreeing, submitted later. Not: immediate setting (Switch), one-of-several (GlassTabs).
- `<Checkbox label="Remember this device" checked={remember} onChange={setRemember} />` — `color` = box while checked (default blue), mark white.
- API: `checked` (default `true`); `onChange`; `label` (`'Remember this device'`, `''` alone); `description`; `name`; `shape` `'rounded'|'circle'` (`'rounded'`); `size` `'sm'|'md'|'lg'` (`'md'`, box 18/22/28 px); `color` (`'#3291FF'`, not CSS variable); `theme`; `disabled` (`false`); `swell` (`1.18` cap growth pressed).
- A11y: `button role="checkbox"`, `aria-checked`, Space; real `<label>` tied; reduced motion: no springs.

## GlassSelect — stretch

List swells out of button as one glass body, neck stretches/snaps, closes in reverse. Install `r/select.json`; https://liquid-glass-interface.pages.dev/docs/select

- Use: one option from short list hidden until asked; form field (`name`). Not: 2–5 fitting one line (GlassTabs), on/off (Switch), several per screen.
- `<GlassSelect label="Delivery" placeholder="Choose a speed" value={speed} onValueChange={setSpeed} options={[{value:'standard',label:'Standard'},{value:'pickup',label:'Pickup',disabled:true}]} />`
- Opening: swells from whole button, neck stretch/snap, jolt, options staggered; closing is opening backwards, reopen mid-close continues. Button wears GlassButton glass; settled list is GlassCard frost, no own light, thin edge, soft shadow. Clear glass needs backdrop to bend.
- Own popup: `GlassPopup` ships with it (menu/popover); import `GlassPopupAnchor`, `GlassPopupSurface`, `useGlassPopup` from `@/components/liquid-glass`. `const popup = useGlassPopup()`; `GlassPopupAnchor` first child of control (`data-glass-host`), `GlassPopupSurface` first child of content (`data-glass-popup`; demo also `data-glass-skip`). Content carries `data-open`/`data-ending-style`, stays mounted till animations finish (UI SDK popups do). Items `role="option"`/`role="menuitem"`/`data-glass-item`, `--glass-i` = queue place. Surface corners from content `rounded-*`; leave ~12 px gap for neck. `useGlassPopup({matchWidth})` default `false`.
- API: `label` ReactNode; `options` `{value,label,disabled?}[]`; `value` `string|null` controlled (`null` none); `defaultValue`; `onValueChange` `(value: string|null) => void`; `placeholder`; `name`; `disabled` (`false`); `className` (16rem wide default).
- A11y: combobox + listbox labelled by `label`; arrows/Home/End, typeahead, Enter, Escape refocuses; disabled skipped; reduced motion instant; no WebGL2 plain frosted list.

## GlassButtonGroup — share

Related actions, one glass body, shared lens: point at any, whole body swells. Install `r/button-group.json`; https://liquid-glass-interface.pages.dev/docs/button-group

- Use: 2–5 actions on same thing (toolbar, map controls, split button). Not: staying-selected choice (GlassTabs), single action (GlassButton), unrelated actions.
- Group is the glass (GlassButton's light/shadow), tinted white light+dark unless `bg-*` on group; `material="clear"` bends page. Items are plain buttons, no own glass/pointer bg — never GlassButton inside (lens in lens bends nothing).
- Nest groups: outer draws no glass, only spacing; single-item group stands apart. Separator + small item = split button. `GlassButtonGroupText` = non-button text. `orientation="vertical"` stacks, separators turn, concentric corners. Icon-only items `px-0` + `aria-label`. Menu: wrap one group in GlassDropdownMenu, trigger on dots, list stretches from whole group.
- API: `orientation` (`'horizontal'`); `size` `'sm'|'md'|'lg'` (`'md'`, 32/40/48 px); `material` `'tinted'|'clear'` (`'tinted'`); `tint` (`0.6`, clear only); rest = div attributes; `GlassButtonGroupItem asChild` (`false`, else button attributes); `GlassButtonGroupSeparator` `className`; `GlassButtonGroupText` span attributes.
- A11y: `role="group"` named by `aria-label`/`aria-labelledby`; items real buttons, Tab each; separators `role="separator"`; no WebGL2 plain CSS colour.

## GlassDropdownMenu — open

Menu swells out of its control as one glass body: own button or whole GlassButtonGroup. Install `r/dropdown-menu.json`; https://liquid-glass-interface.pages.dev/docs/dropdown-menu

- Use: handful of actions on one thing, hidden until asked (Rename/Duplicate/Delete); button-group overflow. Not: staying-selected value (GlassSelect), 2–3 fitting on screen (GlassButtonGroup), several per screen.
- GlassSelect's motion on actions: swells from whole trigger, neck stretch/snap, items staggered, close backwards. Trigger wears GlassButton clear glass — needs backdrop. From a group: wrap only that group + content, `GlassDropdownMenuTrigger asChild` around one `GlassButtonGroupItem`; whole group is anchor, list takes its colour incl. white.
- API: root `open`/`defaultOpen`/`onOpenChange`; `Trigger asChild` (`false`); `Content side` `'top'|'bottom'` (`'bottom'`), `align` `'start'|'center'|'end'` (`'center'`, flips if no room), `sideOffset` (`12` neck gap); `Item onSelect` (closes; `closeOnSelect={false}` keeps open), `destructive` (`false`, red), `disabled` (`false`, skipped); `Separator` `className`.
- A11y: `aria-haspopup` button, `menu`/`menuitem`; arrows/Home/End, typeahead, Enter runs, Escape refocuses trigger; reduced motion instant; no WebGL2 plain frosted list.

## Detail Files

Verbatim upstream section per component: full live-demo source (copy examples as they are), worked examples, API table, accessibility. Open with `muse.read` when using that component and you need an example beyond the usage lines above.

- `~/workspace/custom-skills/local-liquid-glass/references/components/glass-button.md` — clear over grid, tinted colours/sizes, asChild link, over colour with scrim, square corners.
- `~/workspace/custom-skills/local-liquid-glass/references/components/glass-action-button.md` — deploy flow, resetAfter, failing action.
- `~/workspace/custom-skills/local-liquid-glass/references/components/glass-tabs.md` — range + NumberFlow, icons, GlassLens billing switch on own markup.
- `~/workspace/custom-skills/local-liquid-glass/references/components/glass-badge.md` — tile corner, colours, palette, product sale, dock item, clearer over colour, inline.
- `~/workspace/custom-skills/local-liquid-glass/references/components/glass-slide-to-confirm.md` — short xl track, full-width payment, coloured fill + failing action.
- `~/workspace/custom-skills/local-liquid-glass/references/components/glass-card.md` — live cards over sliding colour rows, widgets over wallpaper.
- `~/workspace/custom-skills/local-liquid-glass/references/components/range-slider.md` — brightness with icons, colours.
- `~/workspace/custom-skills/local-liquid-glass/references/components/switch.md` — notifications with description, colours.
- `~/workspace/custom-skills/local-liquid-glass/references/components/checkbox.md` — remember-device, circle shape, colours.
- `~/workspace/custom-skills/local-liquid-glass/references/components/glass-select.md` — delivery select demo, GlassPopup own-popup example.
- `~/workspace/custom-skills/local-liquid-glass/references/components/glass-button-group.md` — nested toolbar with menu, tinted/split/text/sizes, vertical map zoom.
- `~/workspace/custom-skills/local-liquid-glass/references/components/glass-dropdown-menu.md` — options button, toolbar three dots out of a button group.
