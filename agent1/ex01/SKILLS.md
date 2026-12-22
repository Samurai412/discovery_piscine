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
