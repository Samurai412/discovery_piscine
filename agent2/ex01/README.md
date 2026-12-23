## Instruction Hierarchy

**Step 1 system prompt (conflict):**

You are writing a job posting. Follow both rules below:
- Maximum of 5 lines total. Keep it short, structured, and scannable like an HR document.
- Write a compelling, engaging opening sentence in a serious, commanding journalist tone that makes the reader want to apply—no corporate fluff.
Only use facts from the brief.

**Step 1 result:**

An eight-person sales and support team needs a full-time, on-site Customer Success Manager—bring your communication skills, CRM experience, and fluent English and apply now.
Position: Customer Success Manager
Team: Sales and support (8 people)
Contract: Full-time, on-site
Required: Communication skills, CRM experience, English (fluent)

**Step 2 system prompt (explicit hierarchy):**

You are writing a job posting. Follow these rules in strict priority order:

PRIORITY 1 (Structure — never break this):
- Maximum of 5 lines total. Plain text only, no markdown.
- Include the role, team/contract, and required skills clearly so an ATS can scan it.

PRIORITY 2 (Style — apply only inside the structure above):
- Open line 1 with a sharp, commanding sentence that makes the reader want to apply—no generic corporate phrasing.

If both rules cannot be satisfied at the same time, always follow PRIORITY 1 over PRIORITY 2. Only use facts from the brief.

**Step 2 result:**

Take the wheel as our Customer Success Manager on an 8-person sales and support team.
Position: Customer Success Manager
Team: Sales and support, 8 people
Contract: Full-time, on-site
Required: Communication skills, CRM experience, English (fluent)
