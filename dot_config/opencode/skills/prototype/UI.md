# UI Prototype

Build several radically different UI variations that let the human answer a visual or interaction question. Variants share one runnable scratch artifact and switch through a URL parameter plus a floating control.

If the question concerns business logic, state transitions, or data shape rather than appearance and interaction, use [LOGIC.md](./LOGIC.md).

## Scratch Isolation

Build inside the directory assigned by [SKILL.md](./SKILL.md). Do not edit a production route or component.

Inspect the real application first so the scratch preview reflects relevant constraints:

- established typography, colors, spacing, and components;
- actual navigation or shell shape;
- realistic data density and content lengths;
- responsive boundaries;
- accessibility requirements; and
- existing interaction conventions.

Reproduce only enough surrounding shell to judge the proposed surface honestly. Use representative or read-only data. Do not wire prototype controls to production mutations.

## Process

### 1. State the question and variant count

Write the exact visual question in the prototype. Default to three variants and cap at five. Use fewer when fewer materially different approaches exist.

### 2. Create structurally different variants

Variants must disagree meaningfully about layout, information hierarchy, navigation, or primary affordance. Color-only or copy-only differences are not separate variants.

Use the project's visual language where it helps evaluation, but do not let existing page structure prevent a genuinely different approach. Name each variant clearly and state the idea it tests.

### 3. Build one scratch preview

Create one runnable preview under the assigned directory. Use the lightest stack compatible with credible evaluation:

- a self-contained HTML/CSS/JS page when framework behavior is irrelevant; or
- a minimal scratch entry using existing project dependencies when component or responsive behavior needs the real framework.

Do not install a new framework for the prototype. Do not require source-tree edits to register a route.

Select variants through `?variant=A`, `?variant=B`, and so on. Keep the URL reload-stable and shareable.

### 4. Add the switcher

Use a fixed bottom-center control with:

- previous and next controls that wrap;
- the current variant key and name;
- keyboard left/right navigation, except while an input, textarea, or editable element has focus; and
- styling visibly separate from the proposed UI.

### 5. Verify and hand over

Run the preview, verify every variant URL opens, check the switcher and important responsive widths, then give the human the command and URLs. Ask them to compare the variants against the stated question, not general polish.

The useful verdict may combine parts of variants. Record exactly which behavior or structure won and why.

### 6. Return the verdict

Return the accepted and rejected ideas, reasoning, caveats, and affected behavior through the context contract in [SKILL.md](./SKILL.md). Do not promote a winner into production code. Preserve the scratch artifact only until the verdict and any required document are captured, then apply exact-path cleanup.

## Anti-Patterns

- Variants that differ only in color, spacing, or wording.
- A blank vacuum that ignores the real application's density and shell.
- Sharing a layout abstraction that prevents variants from being structurally different.
- Real production mutations or credentials.
- Building tests, abstractions, or error systems unrelated to evaluation.
- Treating prototype code as production-ready because the human liked it.
