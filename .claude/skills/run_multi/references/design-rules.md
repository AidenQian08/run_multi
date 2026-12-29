# Frontend Design Rules for AI Agents

Follow these 20 rules whenever you design or build a frontend. If they conflict, use this priority order: user instructions and the existing design system first, then usability and accessibility, then visual novelty. Do not invent a new style for every page or component.

## The 20 rules

### 1. Decide the direction before writing code
Before coding, state in one sentence: who this is for, the screen's primary job, the primary action, and the visual direction. Replace vague words like "modern," "clean," and "premium" with a concrete reference, such as "a dense financial newspaper," "a calm medical dashboard," or "a playful children's museum map." If the product already has a brand or design system, use it instead of inventing one.

### 2. Give every screen one clear hierarchy
Decide what the user should notice first, second, and third. Make visual weight follow importance using size, weight, color, contrast, spacing, and position. Use one primary call to action per view; make secondary actions visibly quieter and tertiary actions look like links. Apply the squint test: when blurred, the most important element should still stand out. If everything is bold, colorful, boxed, or large, nothing is important.

### 3. Build from a system, never from arbitrary values
Define design tokens before components: colors, type sizes, spacing, radii, shadows, borders, and motion durations. Use CSS variables or the project's token system and reuse existing components. Do not scatter one-off values such as 17px here, 23px there, and a new hex color for every state. Consistency is what makes an interface feel designed.

### 4. Use a constrained spacing scale and group by proximity
Use a 4px-based scale such as 4, 8, 12, 16, 24, 32, 48, 64, and 96px. Start with more whitespace than feels necessary, then remove it deliberately. Related items must be closer to each other than to unrelated items: space inside a group must be smaller than space between groups. Prefer spacing and subtle background shifts over adding borders and cards everywhere.

### 5. Align everything and constrain widths
Every element should share an edge or alignment line with something else. Use a consistent page container and grid. Do not stretch text or forms across the full screen just because space exists: body text should normally be 45–75 characters per line, around 65ch, and forms should usually be 320–560px wide. Left-align body text in left-to-right languages; reserve centered text for short headings or empty states.

### 6. Treat typography as the main design material
Use at most two font families: a distinctive display face when appropriate and a highly readable body/UI face. Choose fonts deliberately for the product; do not default to Inter, Roboto, Arial, or system fonts without a reason, especially for marketing pages. Use a fixed type scale such as 12, 14, 16, 18, 20, 24, 30, 36, 48, and 60px. Body text starts at 16px. Use mainly 400/500 for body and 600/700 for emphasis; avoid weights below 400 in UI.

### 7. Make text effortless to read
Set body line-height to 1.5–1.65 and heading line-height to 1.0–1.25. Tighten large display text slightly, around -0.02em letter-spacing, and add slight positive tracking to small uppercase labels. Do not create hierarchy by shrinking secondary text below 12px; make it lighter in color or weight instead. Check real copy, long words, numbers, and wrapping, not just short placeholder headings.

### 8. Commit to a restrained color palette
Let neutrals do most of the work. Choose one dominant color and one or two sharp accents, each with enough shades for backgrounds, borders, hover states, and text. Use semantic tokens such as background, surface, text-primary, text-secondary, border, primary, success, warning, and danger. Avoid timid palettes where every color gets equal weight. Never communicate status, selection, or errors by color alone; add text, an icon, shape, or position.

### 9. Meet WCAG 2.2 AA accessibility as a floor
Normal text needs at least 4.5:1 contrast; large text and essential UI elements need at least 3:1. Use semantic HTML, real buttons and links, visible labels, descriptive alt text, logical heading order, and a clearly visible keyboard focus indicator. Every action must work by keyboard, focus must not be hidden behind sticky UI, and content must survive 200% zoom. Never remove focus outlines for aesthetics.

### 10. Use familiar patterns instead of reinventing them
Users expect navigation, search, carts, forms, dialogs, tabs, and checkout to work like the products they already know. Put recognizable things in recognizable places, use standard icons with text labels when meaning is not obvious, and make options visible instead of forcing users to remember them. A placeholder is not a label. Be original in composition and voice, not in making basic controls mysterious.

### 11. Reduce choices and reveal complexity gradually
Show the essential choices first. Group related options, highlight a recommended default, and move advanced or rarely used controls behind progressive disclosure. Chunk long navigation, settings, and forms into labeled groups. Do not present ten equally loud buttons, tabs, cards, or menu items and expect the user to sort out your priorities.

### 12. Make important targets big, close, and hard to miss
Primary touch targets should be at least 44×44px, preferably 48×48px on mobile, with roughly 8px or more between adjacent targets. Place the primary action near the content or thumb path it belongs to. Keep destructive actions visually distinct and physically separated from the primary action. Small icon-only buttons need an accessible name and, when meaning is ambiguous, a tooltip or visible label.

### 13. Design every interactive state
For every button, link, input, card, tab, and control, design default, hover, focus-visible, active/pressed, selected, disabled, and loading states where relevant. Hover must not be the only way to discover an action. Disabled controls should explain why when the reason is not obvious. Keep icon style, stroke width, corner radius, shadow, and elevation consistent; nested corners should be smaller than their parent corners.

### 14. Design the unhappy paths, not only the happy path
Every data-driven region needs loading, empty, filtered-empty, error, partial, offline/stale, and success states. Loading skeletons should match the final layout and reserve space so content does not jump. Empty states must say what belongs there, why it is empty, and offer the action that fills it. Errors must say what happened and how to recover. Never ship a blank area, "No data," or "Something went wrong" as the whole design.

### 15. Give immediate feedback and preserve user control
Every click, tap, submission, and toggle needs a visible response. Show progress or a skeleton for waits over about one second, and a way to cancel long operations. Provide undo, back, close, and cancel exits. Confirm destructive or irreversible actions, prevent impossible inputs with constraints, and never erase a user's work after an error, refresh, or navigation mistake.

### 16. Make forms short, forgiving, and specific
Use one column, labels above fields, correct input types, autocomplete attributes, and helpful defaults. Ask only for information needed now. Validate on blur or submit, not aggressively on every keystroke. Put each error beside its field, describe the fix in plain language, move focus to the first problem on submit, and preserve everything the user entered. Accept reasonable input formats and normalize them behind the scenes.

### 17. Design mobile-first and responsive by content
Start with the small-screen layout, then widen until the content needs a breakpoint; do not choose breakpoints only by device names. Test at approximately 320, 375, 768, 1024, and 1440px. There must be no horizontal scrolling, clipped text, overlapping controls, or desktop layout merely shrunk down. Reorder, stack, collapse, or hide secondary content deliberately, and make tables, navigation, dialogs, and dense dashboards adapt rather than overflow.

### 18. Use motion only when it explains something
Animation must provide feedback, continuity, hierarchy, or a deliberate moment of delight. Keep micro-interactions around 100–200ms and component transitions around 200–300ms. Use ease-out for entrances, ease-in for exits, and ease-in-out for in-place movement. Animate transform and opacity, not layout properties. Prefer one orchestrated entrance over making every section fade up on scroll. Always respect prefers-reduced-motion.

### 19. Use real content and avoid generic AI design defaults
Write specific headlines, button labels, empty states, and microcopy. Prefer a verb that names the outcome over generic labels such as "Get started" when a clearer action exists. Use real product screenshots, real data, and relevant imagery; never invent statistics, testimonials, logos, or user counts. Unless the brand requires them, avoid the default AI fingerprint: indigo-to-purple gradients, gradient headline text, glowing blobs, a centered hero followed by three identical icon cards, pill labels above every heading, emoji as icons, identical rounded cards everywhere, and the same font and layout used for every project.

### 20. Verify visually and fix before calling it done
Do not judge the design from code alone. Render and inspect desktop and mobile screenshots. Check hierarchy with the squint test, tab through with a keyboard, test empty/loading/error/long-content states, and look for overflow, misalignment, weak contrast, inconsistent spacing, and accidental horizontal scroll. Reserve image and media dimensions to prevent layout shift. Aim for Core Web Vitals of LCP ≤2.5s, INP ≤200ms, and CLS ≤0.1. Fix what the screenshot reveals, then report what you checked.

## Final self-check before delivering

- Can a first-time user tell what this screen is for and what to do first within five seconds?
- Is there exactly one obvious primary action?
- Are spacing, type, color, radius, shadow, and motion all coming from tokens?
- Does the layout still work at 320px wide and at 200% zoom?
- Are loading, empty, error, disabled, focus, and long-content states designed?
- Could this design belong to any other company? If yes, make one deliberate change to typography, color, composition, imagery, or copy so it belongs to this product.
