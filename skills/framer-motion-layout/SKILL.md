---
name: framer-motion-layout
description: Use when animating React layout changes (reflow, reordering, conditional mount/unmount, shared elements between different components or routes) using Motion for React's (motion/react) layout, layoutId, LayoutGroup, and AnimatePresence, and need to avoid layout-thrash pitfalls.
---

# Motion for React: layout animations

## When to use this
- A React component's size or position changes due to a state update (content growing, a flex/grid reorder, a conditional class) and the change should animate instead of snap.
- You need a "shared element" transition between two different components or route views (a list thumbnail expanding into a detail page, a tab indicator sliding between tabs) using `layoutId`.
- You need exit animations for components being removed from the React tree, which React itself does not support natively (`AnimatePresence`).
- You're coordinating layout animations across a set of siblings that should move together in response to one of them changing (`LayoutGroup`).
- Do NOT use this for drag/gesture-driven animation or scroll-linked value transforms; that is `framer-motion-gestures-drag`. Do NOT use this for imperative non-React JS animation; use `motion-one-waapi` outside of React.

## Mental model
`motion/react` (the React-specific package from the Motion project, formerly branded Framer Motion) layout animation works by intercepting React's own render/commit cycle rather than watching the DOM for changes itself. When a `motion.div` has the `layout` prop and a re-render causes its measured bounding box to differ from before, Motion runs essentially the same First-Last-Invert-Play algorithm as GSAP Flip: it measures the box before the DOM update commits, lets React apply the real DOM/style change, measures again after, computes the delta as a transform, and animates from the inverted (old-position) transform back to identity. Because this hooks into React's lifecycle (via `useLayoutEffect` timing) rather than manual before/after calls, you get this behavior automatically just by adding the `layout` prop, without an explicit `getState`/`from` call pair.

`layoutId` extends this to elements that are not literally the same component instance, and can even be in entirely different parts of the tree (different routes, conditionally rendered branches). Any two `motion` elements sharing the same `layoutId` string are treated by Motion as "the same visual element" for animation purposes: when one unmounts and the other mounts (or both exist momentarily during a transition), Motion computes the transform delta between their two boxes and animates the surviving element smoothly between them, which is what produces the classic "shared element" effect (a card that visually flies from a grid position into an expanded modal, when in React terms they are actually two separate JSX elements).

`LayoutGroup` solves a real synchronization problem: when several sibling `motion` elements each have `layout` and one of them changes size, the OTHERS should also animate their resulting reposition, not simply snap to their new positions while only the triggering element animates smoothly. `LayoutGroup` scopes a shared layout-animation coordination context so that a batch of layout changes triggered by one state update are measured and animated together in the same "flip" pass, keeping the group visually coherent (e.g. an accordion where opening one item pushes siblings down, and the siblings should slide, not jump).

`AnimatePresence` exists because React's reconciler, by the time it removes a component from the tree, has already unmounted it; there is no native hook for "animate before actually removing this DOM node." `AnimatePresence` works by intercepting the unmount: when a child with an `exit` prop would be removed, `AnimatePresence` keeps it mounted in the DOM, plays its `exit` animation, and only then actually removes it. Its `mode` prop controls how this interacts with a simultaneously-entering replacement: `'sync'` (default) animates enter and exit at the same time, `'wait'` waits for the exiting element to fully finish before mounting/animating the entering one, and `'popLayout'` removes the exiting element from document flow immediately (via absolute positioning) so surrounding layout can reflow into its space while it finishes animating out, rather than the exiting element continuing to occupy layout space during its own exit.

Layout-thrash pitfalls arise because `layout` animation requires the FLIP measurement pass on every relevant re-render; components with expensive render trees, or a `layout` prop applied too broadly (e.g. on every item of a very large list when only one item's size actually changed), force repeated measurement passes that add up. This is a real, measurable cost, distinct from ordinary React re-render cost.

## Setup
```bash
npm install motion
```
```jsx
import { motion, AnimatePresence, LayoutGroup } from 'motion/react';
```
Pinned reference: `motion@^11` (the unified package; the React entry point is the `motion/react` subpath). The older standalone `framer-motion` package still works and re-exports the same API for existing codebases, but new projects should use `motion/react` per the project's current distribution.

## Core API
| API | Signature | Note |
|---|---|---|
| `<motion.div layout />` | prop | Enables automatic FLIP-style animation of position/size changes. |
| `layout="position"` | prop value | Animates position only, skips size/scale compensation; cheaper when size never changes. |
| `layout="size"` | prop value | Animates size only, skips position. |
| `layoutId="name"` | prop | Links two different elements as one shared-element transition target. |
| `<AnimatePresence>` | wrapper component | Enables exit animations for direct children with `exit` and a stable `key`. |
| `mode` (on `AnimatePresence`) | `'sync'`\|`'wait'`\|`'popLayout'` | Controls enter/exit overlap behavior. |
| `<LayoutGroup id="...">` | wrapper component | Coordinates layout animation timing across sibling `motion` elements. |
| `initial` / `animate` / `exit` | props | Variant objects or inline value objects for the three lifecycle animation states. |
| `transition` | prop | Per-element timing/easing/type config, including for the layout animation itself. |
| `layoutDependency` | prop | Restricts layout re-measurement to only run when this value changes, an optimization escape hatch. |
| `onLayoutAnimationStart` / `onLayoutAnimationComplete` | callback props | Hook into the layout animation's lifecycle. |
| `useIsPresent()` | hook | Inside an exiting component, tells you whether it is still present or currently animating out. |

## Recipes

### Auto-animating height change on expand/collapse
An accordion item smoothly resizes instead of snapping when content is toggled.
```jsx
import { motion } from 'motion/react';
import { useState } from 'react';

function AccordionItem({ title, children }) {
  const [open, setOpen] = useState(false);

  return (
    <motion.div layout className="accordion-item">
      <button onClick={() => setOpen(!open)}>{title}</button>
      {open && (
        <motion.div
          layout
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          exit={{ opacity: 0 }}
        >
          {children}
        </motion.div>
      )}
    </motion.div>
  );
}
```

### Shared element transition between a grid and a detail view
A card visually expands into a detail panel using `layoutId`, even though they are different components.
```jsx
import { motion, AnimatePresence } from 'motion/react';
import { useState } from 'react';

function Gallery({ items }) {
  const [selectedId, setSelectedId] = useState(null);

  return (
    <>
      <div className="grid">
        {items.map((item) => (
          <motion.div
            key={item.id}
            layoutId={`card-${item.id}`}
            className="card"
            onClick={() => setSelectedId(item.id)}
          >
            <motion.img layoutId={`image-${item.id}`} src={item.thumb} />
          </motion.div>
        ))}
      </div>
      <AnimatePresence>
        {selectedId && (
          <motion.div
            layoutId={`card-${selectedId}`}
            className="detail-overlay"
            onClick={() => setSelectedId(null)}
          >
            <motion.img
              layoutId={`image-${selectedId}`}
              src={items.find((i) => i.id === selectedId).full}
            />
          </motion.div>
        )}
      </AnimatePresence>
    </>
  );
}
```

### Sliding tab indicator with layoutId
A single indicator element moves between tab positions using the shared-layoutId technique.
```jsx
import { motion } from 'motion/react';
import { useState } from 'react';

function Tabs({ items }) {
  const [active, setActive] = useState(items[0]);

  return (
    <div className="tabs">
      {items.map((item) => (
        <button key={item} className="tab" onClick={() => setActive(item)}>
          {item}
          {active === item && (
            <motion.div
              layoutId="tab-indicator"
              className="tab-indicator"
              transition={{ type: 'spring', stiffness: 400, damping: 32 }}
            />
          )}
        </button>
      ))}
    </div>
  );
}
```

### List reordering with LayoutGroup keeping siblings coherent
Removing or reordering items animates the remaining siblings sliding into their new positions together.
```jsx
import { motion, AnimatePresence, LayoutGroup } from 'motion/react';

function TaskList({ tasks, onRemove }) {
  return (
    <LayoutGroup>
      <AnimatePresence mode="popLayout">
        {tasks.map((task) => (
          <motion.div
            key={task.id}
            layout
            initial={{ opacity: 0, scale: 0.9 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0, scale: 0.9 }}
            transition={{ duration: 0.25 }}
            className="task-row"
          >
            {task.title}
            <button onClick={() => onRemove(task.id)}>Remove</button>
          </motion.div>
        ))}
      </AnimatePresence>
    </LayoutGroup>
  );
}
```

### Route-level shared element transition
A card in a list view morphs into the hero image of a detail route, using layoutId across route boundaries.
```jsx
import { motion } from 'motion/react';

function ListCard({ item, onOpen }) {
  return (
    <motion.div layoutId={`hero-${item.id}`} onClick={() => onOpen(item.id)} className="list-card">
      <motion.img layoutId={`hero-img-${item.id}`} src={item.thumb} />
    </motion.div>
  );
}

function DetailRoute({ item }) {
  return (
    <motion.div layoutId={`hero-${item.id}`} className="detail-hero">
      <motion.img layoutId={`hero-img-${item.id}`} src={item.full} />
    </motion.div>
  );
}
```

### Modal enter/exit with popLayout preventing surrounding jump
The page content behind a closing modal reflows immediately rather than waiting for the exit animation.
```jsx
import { motion, AnimatePresence } from 'motion/react';

function Toast({ toasts }) {
  return (
    <AnimatePresence mode="popLayout">
      {toasts.map((toast) => (
        <motion.div
          key={toast.id}
          layout
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          exit={{ opacity: 0, x: 100 }}
          transition={{ duration: 0.3 }}
          className="toast"
        >
          {toast.message}
        </motion.div>
      ))}
    </AnimatePresence>
  );
}
```

## Tuning the feel
- Layout reflow (accordion, reorder): 200-350ms, spring `{ type: 'spring', stiffness: 300, damping: 30 }` or `{ duration: 0.25, ease: 'easeInOut' }`; layout changes read best with slight physical settle rather than a linear tween.
- Shared-element transitions (card to detail): 300-450ms, spring with `stiffness: 350-500, damping: 30-38` for a controlled, non-bouncy arrival; too low damping on a large size change looks like the element is wobbling rather than confidently transitioning.
- Tab indicator slides: fast springs, `stiffness: 400-500, damping: 30-35`, since a UI selection indicator should feel immediate and precise, not floaty.
- Exit animations should generally be quicker than the corresponding entrance, 150-250ms, since by the time something exits the user has already decided to move on.
- `layoutDependency` should be used whenever a `motion.div` with `layout` sits inside a component that re-renders frequently for unrelated reasons (e.g. a parent re-rendering on every keystroke elsewhere); without it, Motion re-measures on every render even when the actual layout never changed.

## Performance
- `layout` triggers a measurement pass (bounding box read) on every re-render of that component; applying `layout` broadly across large lists (hundreds of items) when only a handful actually change size causes redundant measurement work. Use `layout="position"` instead of full `layout` when only position, not size, ever changes, since it skips the size/scale compensation math.
- `layoutId` shared-element transitions require Motion to track and diff every element on the page sharing that id; keep `layoutId` values genuinely unique per logical shared element, and never reuse the same `layoutId` for unrelated elements simultaneously present in the tree, which produces undefined/incorrect matching behavior.
- `AnimatePresence` keeps exiting components mounted (and their effects/subscriptions running) until the exit animation completes; a component with expensive effects or subscriptions should guard against re-triggering expensive work while exiting (check `useIsPresent()` to short-circuit).
- `LayoutGroup` batches measurement across its scope, which is more efficient than independent unlinked `layout` components animating a coordinated change, but scoping `LayoutGroup` too broadly (wrapping an entire page) forces every layout-animated descendant to participate in one synchronized measurement pass even when most of the change is localized; scope it to the actual coordinated unit (one accordion, one list) not the whole app.
- Nesting many independently `layout`-animated components deeply (a `layout` div inside a `layout` div inside a `layout` div) multiplies FLIP measurement passes; profile with React DevTools Profiler plus the browser Performance panel if a deeply nested layout tree feels janky, and flatten or scope `layout` props to only where change actually occurs.

## Accessibility
```jsx
import { motion, useReducedMotion, AnimatePresence } from 'motion/react';

function RevealCard({ children }) {
  const shouldReduceMotion = useReducedMotion();

  return (
    <motion.div
      layout
      initial={{ opacity: 0, y: shouldReduceMotion ? 0 : 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: shouldReduceMotion ? 0 : 0.3 }}
    >
      {children}
    </motion.div>
  );
}
```
`useReducedMotion()` reads `prefers-reduced-motion` reactively and re-renders on change, which is the idiomatic way to branch motion values inside React rather than reading `matchMedia` manually in an effect. For shared-element (`layoutId`) transitions specifically, when reduced motion is requested, prefer keeping the transform-based transition but reducing it to a near-zero duration rather than removing `layoutId` entirely, since abruptly changing DOM structure/keys can otherwise cause a focus loss; after a modal/detail view driven by `AnimatePresence` finishes entering, move focus into it (`ref.current.focus()` in `onAnimationComplete` or an effect keyed to presence) and return focus to the trigging element after it exits.

## Anti-slop rules
- Do not apply `layout` to every `motion` element in a tree "just in case." Each one is a real measurement cost; add it only where a genuine size/position change needs to animate.
- Do not reuse the same `layoutId` across more than two elements simultaneously present in the DOM; Motion's shared-element matching assumes at most one "from" and one "to" element active in a given transition.
- Do not skip `LayoutGroup` when a state change affects the layout of multiple sibling `motion` elements at once (e.g. removing a list item); without it, only the directly-changed element animates smoothly while its siblings snap to their new positions.
- Do not use `mode="sync"` (the default) for modal/overlay exit transitions where the underlying page content needs to reflow into the closing element's space; use `mode="popLayout"` or the reflow will visibly wait for the exit animation to finish.
- Do not give every `AnimatePresence` child the identical `initial`/`animate`/`exit` object regardless of context; a toast, a modal, and a list item exiting should not all use the exact same generic fade-and-scale.
- Do not forget a stable, unique `key` on every `AnimatePresence` child; React's reconciliation (and thus Motion's own enter/exit detection) depends on key identity, and an index-based key on a reorderable list breaks exit animations silently.
- Do not chain more than 2-3 nested `layoutId` shared-element hops in a single user flow (grid to detail to full-screen to a different route); each hop's FLIP calculation compounds complexity, and users lose track of "what is the same object" past a couple of hops anyway.

## Checklist
- [ ] `layout` applied only to elements whose position/size genuinely changes, not blanket-applied.
- [ ] `layoutId` values unique per logical shared element, at most one "from" and one "to" instance present at a time.
- [ ] `LayoutGroup` wraps any set of siblings that should reflow together.
- [ ] `AnimatePresence mode` chosen deliberately (`sync`/`wait`/`popLayout`) based on whether surrounding content should reflow immediately.
- [ ] Every `AnimatePresence` child has a stable, unique `key`.
- [ ] `useReducedMotion()` branch implemented for layout/shared-element transitions.
- [ ] Focus moved into newly-entered shared-element views and restored on exit.
- [ ] Profiled with React DevTools + Performance panel if any `layout` tree is deeply nested or contains large lists.
