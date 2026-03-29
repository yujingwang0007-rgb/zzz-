# Codebase-to-Course Skill

## Core Purpose
This skill transforms any codebase into an interactive, single-page HTML course designed for "vibe coders"—people who direct AI coding tools without formal CS training. The skill explains how code actually works in plain English, helping learners steer AI better, spot bugs, and make smarter architectural decisions.

## Target Learner Profile
The ideal learner is someone who builds software through natural language instructions to AI but lacks traditional computer science education. They need enough technical knowledge to:
- Direct AI coding tools effectively
- Detect when AI makes mistakes
- Debug issues independently
- Discuss decisions confidently with engineers
- Learn precise vocabulary for communicating with AI agents

Importantly, these learners are NOT trying to become software engineers—they want coding as a superpower for their existing skills.

## Key Triggering Phrases
The skill activates when users mention: "turn this into a course," "explain this codebase interactively," "teach this code," "interactive tutorial from code," or similar requests.

## The Four-Phase Process

**Phase 1: Codebase Analysis**
Thoroughly read key files to understand main components, user journeys, data flows, APIs, engineering patterns, and the tech stack's rationale.

**Phase 2: Curriculum Design**
Structure 5-8 modules that progress from product behavior (what users see) to implementation details (what's underneath). Each module connects back to practical skills: steering AI, debugging, making decisions.

**Phase 3: Build the Course**
Generate a self-contained HTML file with embedded CSS/JavaScript. Build one module at a time, implementing foundation first, then content progressively, finishing with a polish pass.

**Phase 4: Review**
Open the course in a browser for user feedback on content, design, and interactivity.

## Content Philosophy

**Show, Don't Tell—Aggressively Visual**
Text blocks must stay under 2-3 sentences. At least 50% of each screen should be visual (diagrams, animations, cards). Convert lists into cards, sequences into flow diagrams, and code explanations into side-by-side English translations.

**Code ↔ English Translations**
Every code snippet gets a parallel plain-English explanation. Code appears as-is from the project (never modified), and explanations describe what each line does without jargon.

**One Concept Per Screen**
No cramming. If more space is needed, add another screen rather than densifying content.

**Metaphors First, Then Reality**
Introduce concepts with everyday analogies (a database as a library, auth as a bouncer), then ground it in actual code. Critically: never recycle metaphors across modules—each concept deserves a natural, organic comparison.

**Learn by Tracing**
Follow real data flows through the app: "When you click that button, here's the journey your data takes." This works because learners already understand the user experience.

**Glossary Tooltips—No Term Left Behind**
Every technical term (API, DOM, callback, middleware, software names, acronyms, programming concepts) gets a dashed-underline tooltip on first use. Tooltips appear on hover or tap with 1-2 sentence definitions. This ensures learners never need to leave the page to Google unfamiliar vocabulary.

## Mandatory Interactive Elements
Every course must include:
- **Group Chat Animation** – iMessage-style conversations between components
- **Message Flow/Data Flow Animation** – step-by-step packet visualization between actors
- **Code ↔ English Translation Blocks** – at least one per module
- **Quizzes** – at least one per module (scenario-based, not memorization)
- **Glossary Tooltips** – on every technical term, first use per module

## Quiz Philosophy
Quizzes test *application*, not memorization. Effective quiz types include:
- Scenario-based questions ("Where would you look if X broke?")
- Debugging exercises ("What would cause this symptom?")
- Architecture decisions ("Frontend or backend? Why?")
- Tracing exercises ("Follow the data path")

Poor quiz types include: definitions, file-name recall, syntax memorization, or anything answerable by scrolling backward.

## Design Identity
The visual style resembles a beautiful developer notebook: warm off-white backgrounds (#FAF7F2), one bold accent color (default vermillion #D94F30), distinctive typography (Bricolage Grotesque display, DM Sans body, JetBrains Mono code), generous whitespace, alternating module backgrounds, and subtle warm shadows. No cold whites or harsh blacks.

## Critical Gotchas to Avoid

1. **Tooltip Clipping** – Tooltips must use `position: fixed` and be appended to `document.body` to avoid being clipped by overflow containers
2. **Insufficient Tooltips** – Over-tooltip rather than under-tooltip; assume zero prior knowledge
3. **Text Walls** – Keep paragraphs to 2-3 sentences; convert longer content to visuals
4. **Recycled Metaphors** – Each concept needs its own metaphor; never default to restaurant/kitchen analogies
5. **Modified Code Snippets** – Use exact code from the project; choose naturally short excerpts rather than editing
6. **Memory-Based Quizzes** – Test application and understanding, not recall
7. **Mandatory Scroll Snap** – Use `proximity`, never `mandatory`, which traps users
8. **Rushed Module Writing** – Build one module at a time to maintain quality
9. **Missing Interactivity** – Every module needs at least one interactive element
10. **Horizontal Code Scrollbars** – Use `white-space: pre-wrap` so code wraps instead of scrolling

---

## Design System Reference

**Color Strategy:** Aged-paper background (`#FAF7F2`), warm grays for hierarchy, single bold accent (default vermillion `#D94F30`). Alternatives: coral, teal, amber, forest green.

**Typography:** Three families — `Bricolage Grotesque` (display/headings), `DM Sans` (body), `JetBrains Mono` (code). 1.25 modular scale from 12px labels to 60px module numbers.

**Spacing:** 4px base increment modular scale. `--content-width: 800px` standard reading measure.

**Responsive:** Breakpoints at 768px (tablet) and 480px (mobile). Stack two-column layouts vertically on mobile.

**Navigation:** Progress bar + dot indicators tracking scroll. Keyboard arrow-key module traversal. Intersection Observer for staggered scroll-triggered animations.

**Code Display Rule:** Snippets must be exact copies from the real codebase — never modified, trimmed, or simplified. Use `white-space: pre-wrap` to prevent horizontal scrollbars entirely.

**CSS tokens to use:** `--color-accent`, `--color-surface`, `--color-bg-code`, `--shadow-md`, `--radius-md`, `--font-mono`, `--duration-normal`, `--ease-out`, actor colors (`--color-actor-1`, etc.)

---

## Interactive Elements Reference

17 interactive teaching elements available:

1. **Code ↔ English Translation Blocks** — `grid-template-columns: 1fr 1fr`, conversational explanations ("Include our API key so the server knows who we are")
2. **Multiple-Choice Quizzes** — deselection logic, per-option feedback, disabled after submission; correct=green, incorrect=red with correct highlighted
3. **Drag-and-Drop Matching** — HTML5 Drag API (desktop) + touch handlers via `document.elementFromPoint()` (mobile)
4. **Group Chat Animation** — iMessage-style with typing indicator dots, staggered keyframe delays, `playChatNext()` / `playChatAll()`
5. **Message/Data Flow Animation** — step-by-step packet visualization between actors
6. **Interactive Architecture Diagram** — hoverable system components with tooltips
7. **Layer Toggle Demo** — tabs showing HTML/CSS/JS progression
8. **Spot the Bug Challenge** — code inspection with reveal explanations
9. **Scenario Quiz** — situational decision-making questions
10. **Callout Boxes** — accent/info/warning variants for insight highlights
11. **Pattern/Feature Cards** — grid layouts for concepts and components
12. **Flow Diagrams** — horizontal step sequences (stack vertically on mobile, rotate arrows)
13. **Permission/Config Badges** — annotated settings with descriptions
14. **Glossary Tooltips** — `position: fixed`, appended to `document.body`, flip logic (appear below if insufficient space above), hover (desktop) + tap (mobile)
15. **Visual File Tree** — nested flex with left borders for hierarchy, muted secondary descriptions
16. **Icon-Label Rows** — feature lists replacing bullet points
17. **Numbered Step Cards** — left accent borders + numbered circles, replacing traditional numbered lists
