# Motion for React (layout) reference

## layout prop variants
| Value | Behavior |
|---|---|
| `layout` (boolean `true`) | Animates both position and size changes with full scale-compensation for children. |
| `layout="position"` | Animates only x/y position, skips size interpolation entirely; cheapest option when size is static. |
| `layout="size"` | Animates only width/height, skips position; rare, used when position is otherwise pinned. |
| `layout="preserve-aspect"` | Maintains aspect ratio during size interpolation, useful for media elements. |

## AnimatePresence props
| Prop | Type | Note |
|---|---|---|
| `mode` | `'sync'` \| `'wait'` \| `'popLayout'` | Enter/exit overlap and layout-participation behavior. |
| `initial` | boolean | When `false`, skips the entrance animation for children present on first mount. |
| `onExitComplete` | function | Fires once all exiting children in the current batch have finished. |
| `custom` | any | Passed through to `variants` functions on children, useful for direction-aware enter/exit (e.g. carousel next/prev). |

## LayoutGroup props
| Prop | Type | Note |
|---|---|---|
| `id` | string | Namespaces `layoutId` values within this group, allowing the same short `layoutId` string to be reused safely across separate unrelated groups. |
| `inheritId` | boolean | Controls whether nested `LayoutGroup`s inherit the parent's id namespace. |

## transition prop shape for layout animations
```jsx
<motion.div
  layout
  transition={{
    layout: { type: 'spring', stiffness: 350, damping: 32 }, // controls the layout FLIP animation specifically
    opacity: { duration: 0.2 }, // separate timing for a co-occurring opacity animate prop
  }}
/>
```
Scoping `transition.layout` separately from other animated properties on the same element lets you give the layout reflow spring physics while a simultaneous opacity fade uses a plain duration/easing tween.

## Additional recipes

### Direction-aware carousel using AnimatePresence custom prop
```jsx
import { motion, AnimatePresence } from 'motion/react';
import { useState } from 'react';

const variants = {
  enter: (direction) => ({ x: direction > 0 ? 300 : -300, opacity: 0 }),
  center: { x: 0, opacity: 1 },
  exit: (direction) => ({ x: direction > 0 ? -300 : 300, opacity: 0 }),
};

function Carousel({ slides }) {
  const [[index, direction], setState] = useState([0, 0]);

  const paginate = (newDirection) => {
    setState([(index + newDirection + slides.length) % slides.length, newDirection]);
  };

  return (
    <div className="carousel">
      <AnimatePresence initial={false} custom={direction} mode="popLayout">
        <motion.div
          key={index}
          custom={direction}
          variants={variants}
          initial="enter"
          animate="center"
          exit="exit"
          transition={{ duration: 0.3 }}
        >
          {slides[index]}
        </motion.div>
      </AnimatePresence>
      <button onClick={() => paginate(-1)}>Prev</button>
      <button onClick={() => paginate(1)}>Next</button>
    </div>
  );
}
```

### Scoping layoutId within a namespaced LayoutGroup to avoid id collisions
```jsx
import { motion, LayoutGroup } from 'motion/react';

function ProductRow({ id, title }) {
  return (
    <LayoutGroup id={`row-${id}`}>
      <motion.div layoutId="highlight" className="row-highlight" />
      <span>{title}</span>
    </LayoutGroup>
  );
}
```
Each `ProductRow` instance can safely use the same short `layoutId="highlight"` without colliding, since `LayoutGroup id` namespaces it per row.

### Deferred layout measurement with layoutDependency
```jsx
import { motion } from 'motion/react';

function ExpandableRow({ expanded, filterVersion, children }) {
  return (
    <motion.div layout layoutDependency={filterVersion}>
      {expanded && children}
    </motion.div>
  );
}
```
`layoutDependency` skips re-measurement on renders where `filterVersion` is unchanged, even if the component re-renders for other reasons.

## Gotchas
- `layout` animations measure `getBoundingClientRect()`-equivalent boxes; elements with `transform` applied by OTHER code (e.g. a CSS hover transform) at measurement time can produce an incorrect delta, since the measured box already includes that transform. Avoid combining externally-applied transforms with `layout` on the same element.
- A `motion.div` with `layout` inside a `position: fixed` or `position: sticky` ancestor can measure unexpected coordinates across scroll; test layout animations specifically while the page is scrolled, not only at scroll-top.
- `AnimatePresence` only detects exits for DIRECT children; wrapping the actual conditionally-rendered element in an intermediate non-motion wrapper component breaks exit detection, since `AnimatePresence` needs to see the `key`-bearing `motion` element disappear directly from its children array.
- Changing a `layoutId` value dynamically on the same element (rather than having two separate elements with a fixed shared id) does not itself trigger a shared-element transition; the transition is driven by one element unmounting/mounting while another with the same id exists, not by mutating the prop in place.
- `mode="wait"` on `AnimatePresence` delays the entering element's mount until the exiting one fully finishes, which can look like an unwanted blank gap if the exit animation is slow; only use `wait` when the visual design intentionally wants no overlap (e.g. full-screen route transitions), not for lists or toasts.
- Server-rendered React (SSR/Next.js) initial paint has no client JS yet, so `layout` and `layoutId` transitions cannot occur before hydration; ensure the non-animated initial HTML/CSS state is visually acceptable on its own before hydration completes, since there will be a moment where it is static.
- Combining `layout` with CSS `transition` properties on the same DOM element (e.g. a lingering `transition: all 0.2s` in a stylesheet) causes the two systems to fight, producing stutter; ensure no competing CSS transitions target properties Motion's layout animation also drives (transform primarily).
