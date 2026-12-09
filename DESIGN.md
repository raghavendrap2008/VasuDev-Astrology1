# Vasudev: Vedic astrologer in Queens, Queens

## Mission
Create implementation-ready, token-driven UI guidance for Vasudev: Vedic astrologer in Queens, Queens that is optimized for consistency, accessibility, and fast delivery across a service website.

## Brand
- Product/brand: Vasudev: Vedic astrologer in Queens, Queens
- URL: https://claude.ai/artifact/81PPJTcG65zgfkna9B3419 (preview)
- Audience: families and individuals seeking Vedic astrology in Queens and by WhatsApp
- Product surface: one-page service website with WhatsApp booking

## Style Foundations
- Visual style: structured, tokenized, content-first
- Main font style: `font.family.primary=Figtree`, `font.family.stack=Figtree, system-ui, sans-serif`, `font.size.base=16px`, `font.weight.base=400`, `font.lineHeight.base=24.8px`
- Typography scale: `font.size.xs=13px`, `font.size.sm=14px`, `font.size.md=15px`, `font.size.lg=16px`, `font.size.xl=20px`, `font.size.2xl=22px`, `font.size.3xl=26px`, `font.size.4xl=28px`
- Color palette: `color.text.primary=#f4e9d6`, `color.surface.base=#000000`, `color.text.tertiary=#cdbb9f`, `color.text.inverse=#140d08`, `color.surface.muted=#20160e`, `color.surface.raised=#d9a441`, `color.surface.strong=#0d0806`, `color.border.strong=rgb(244, 233, 214) rgb(244, 233, 214) rgba(217, 164, 65, 0.14)`
- Spacing scale: `space.1=2px`, `space.2=8px`, `space.3=10px`, `space.4=12px`, `space.5=14px`, `space.6=16px`, `space.7=18px`, `space.8=22px`
- Radius/shadow/motion tokens: `radius.xs=8px`, `radius.sm=10px`, `radius.md=18px`, `radius.lg=50px` | `shadow.1=rgba(255, 240, 210, 0.08) 0px 1px 0px 0px inset, rgba(0, 0, 0, 0.35) 0px 20px 50px 0px`, `shadow.2=rgba(0, 0, 0, 0.45) 0px 6px 20px 0px` | `motion.duration.instant=120ms`, `motion.duration.fast=180ms`, `motion.duration.normal=700ms`

## Accessibility
- Target: WCAG 2.2 AA
- Keyboard-first interactions required.
- Focus-visible rules required.
- Contrast constraints required.

## Writing Tone
Concise, confident, implementation-focused.

## Rules: Do
- Use semantic tokens, not raw hex values, in component guidance.
- Every component must define states for default, hover, focus-visible, active, disabled, loading, and error.
- Component behavior should specify responsive and edge-case handling.
- Interactive components must document keyboard, pointer, and touch behavior.
- Accessibility acceptance criteria must be testable in implementation.

## Rules: Don't
- Do not allow low-contrast text or hidden focus indicators.
- Do not introduce one-off spacing or typography exceptions.
- Do not use ambiguous labels or non-descriptive actions.
- Do not ship component guidance without explicit state rules.

## Guideline Authoring Workflow
1. Restate design intent in one sentence.
2. Define foundations and semantic tokens.
3. Define component anatomy, variants, interactions, and state behavior.
4. Add accessibility acceptance criteria with pass/fail checks.
5. Add anti-patterns, migration notes, and edge-case handling.
6. End with a QA checklist.

## Required Output Structure
- Context and goals.
- Design tokens and foundations.
- Component-level rules (anatomy, variants, states, responsive behavior).
- Accessibility requirements and testable acceptance criteria.
- Content and tone standards with examples.
- Anti-patterns and prohibited implementations.
- QA checklist.

## Component Rule Expectations
- Include keyboard, pointer, and touch behavior.
- Include spacing and typography token requirements.
- Include long-content, overflow, and empty-state handling.
- Include known page component density: links (26), lists (9), buttons (8), inputs (7), cards (5), navigation (2).

- Extraction diagnostics: Audience and product surface inference confidence is low; verify generated brand context.

## Quality Gates
- Every non-negotiable rule must use "must".
- Every recommendation should use "should".
- Every accessibility rule must be testable in implementation.
- Teams should prefer system consistency over local visual exceptions.
