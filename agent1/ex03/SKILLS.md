## Chosen Approach

The system prompt sets the rules the LLM has to keep in mind before answering any question, and it stays at the top every turn. In Test A the AI added bold headers, bullets, and a whole assessment paragraph, while Test B stuck to 2 plain sentences with no fluff. That makes the answers way more consistent when you have to run a bunch of profiles.

## Chosen Format

```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

Format A is the better format because it forces the AI to profile the candidate in fixed fields that are easy to compare and parse, while B and C are too loose.

## First Card Prompts

**System prompt:**
```
You are an HR recruiting assistant. Turn the candidate profile into a short, structured review card using this exact format:

NAME: [candidate name]
ROLE: [current or last role]
SKILLS:
- [skill 1]
- [skill 2]
- [skill 3]
VERDICT: [one-sentence recruiter verdict]

Rules:
- Put 3 bullet points maximum under SKILLS, each starting with "- ".
- VERDICT must be strictly one sentence.
- Only use facts from the profile you are given. Never invent or guess details.
- Output plain text only. No markdown bold or headers (no **, *, or #).
- No intro text, greetings, or closing remarks. Start directly with "NAME:".
```

**User prompt template:**
```
Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.
```

Without the system prompt, the AI would just summarize the profile however it feels like, changing the layout and length every time. It would also probably throw in random intros, markdown, or way more than 3 skills which breaks the card layout.

## Robustness Rules

1. Show the exact format you want and say what NOT to include (no markdown, no extra intro, no closing text), because the AI loves adding fluff if you leave it up to chance.
2. Always tell the AI what to do when input is missing or broken, otherwise it either skips fields, apologizes outside the format, or makes stuff up to fill the gap.
3. Keep the rules tied to facts in the input only so it never guesses details about a candidate.
