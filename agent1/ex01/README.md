## Format Tests

**Format A — Labeled fields:**

System prompt used:
```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```

Result:
```
PROFILE: Sophie Bernard is a business administration graduate with three years of experience as a customer support manager.
STRENGTHS: She possesses strong conflict resolution skills, proficiency in CRM tools, and fluent English communication.
WATCH OUT: Her profile lacks quantifiable metrics demonstrating her impact on team performance or customer satisfaction.
```

**Format B — Bullet list:**

System prompt used:
```
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
```

Result:
```
- Sophie brings three years of relevant leadership experience as a customer support manager.
- Her skills in conflict resolution and CRM tools are strong assets for client-facing operations.
- Fluent English and a Bachelor in Business Administration make her well-suited for international business environments.
- Her profile lacks details regarding the size of the team she managed and the specific CRM platforms she has used.
- An initial screening interview should explore quantifiable achievements such as customer satisfaction scores and ticket resolution metrics.
- I recommend advancing her to a first-round interview to assess her management style and technical proficiency.
```

**Format C — One-line verdict:**

System prompt used:
```
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.
```

Result:
```
SHORTLIST: Sophie Bernard is a strong candidate with three years of customer support management experience, relevant CRM and conflict resolution skills, fluent English, and a Bachelor in Business Administration.
```

**Recommendation:**
I would recommend Format A to the hiring committee because the exact same three labels show up on every candidate, which makes it easy to scan and easy for an ATS to parse. Format B lets the number of bullets change from person to person, and Format C leaves out way too much detail for a real review.
