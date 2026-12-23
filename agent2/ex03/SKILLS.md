# SKILLS.md — Communications

## Persona Combination

**What worked, what conflicted, how Test C compares (3 sentences):**
Test A completely broke on a job brief because my `agent1` HR prompt was built strictly for candidate cards, while Test B wrote a really strong posting but ignored structure limits and added headers, markdown, and extra stuff not in the brief. What conflicted was that Abdallah's journalist voice wants space to be dramatic and punchy, while the HR rules keep everything plain text, short, and stuck to facts. Test C ended up way cleaner and more usable than A or B—it kept the exact fields and plain-text formatting while still carrying a bit of that serious first-principles tone.

**Which instruction the AI prioritized in Test C (1 sentence):**
In Test C, the AI clearly prioritized the HR structure constraints over the journalist voice, keeping every field tight and skipping all the markdown and drama.

---

## Instruction Hierarchy

**What changed and why hierarchy matters (2 sentences):**
In Step 1 the AI squeezed all the job details into a clunky opening sentence so it could cram both rules into 5 lines, while Step 2 separated them cleanly with a punchy opening line and a scannable layout underneath. Making the hierarchy explicit matters because otherwise the AI has to guess which constraint to bend when they pull in opposite directions.

**Which instruction takes priority in a job posting, and why (1 sentence):**
In a job posting, structure should generally take priority over style because if the layout breaks or an ATS can't scan it properly, candidates never even get to read the good writing.

---

## First Posting

**Why I chose that specific excerpt as style reference (1 sentence):**
I picked the bio excerpt of Abdallah Arabi from my `agent0` `SKILLS.md` because it captures his "first-principles" mindset and serious, commanding tone in just three sentences.

**How the style reference changed the output (2 sentences):**
Compared to just describing the style in words, adding the style reference made the posting noticeably sharper and less generic—for example, lines like *"This is not a support role; you are building the core systems that move our data"* sound way more direct than typical HR copy. It stopped the AI from slipping back into bland corporate buzzwords while still respecting the exact plain-text fields.

---

## Publish It

**What surprised me about how the AI handled the language change (2 sentences):**
What surprised me most is that the voice carried over into Arabic really well—even keeping the sharp contrasts like "not a decoration, a strategic decision" on the Brand Designer posting. On the structure side, the AI kept the exact same 4-section layout and bullet count, although it left the section labels (`TITLE:`, `ABOUT:`, `REQUIREMENTS:`, `CLOSING:`) in English instead of translating them into Arabic.

**3 tips for consistent content across different inputs:**
1. Always put structure rules at Priority 1 before adding any voice or style instructions, otherwise the AI will bend the layout whenever a brief is long or unusual.
2. Give a concrete style reference excerpt instead of vague words like "engaging" or "professional," so a technical role, a creative role, and a management role all sound like they came from the same company.
3. Explicitly ban markdown, intros, and invented details—and test on completely different inputs and languages before trusting the prompt, since small things like untranslated labels only show up when you actually run it.
