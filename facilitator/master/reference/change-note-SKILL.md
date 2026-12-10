---
name: change-note
description: Writes a change note for a change to a program or a service, in the team format, and adds it to docs/CHANGES.md. Use when the user asks for a change note, a change record or a release note.
user-invocable: true
---
Write a change note and add it at the top of docs/CHANGES.md. Create the file if it does not exist.

Use exactly this format:

## <short title in plain English>
- Date: <YYYY-MM-DD>. If you do not know today's date, ask the user.
- Why: <the business reason, in one sentence>
- What changed: <one or two sentences in business words. No code.>
- Where: <the files, folders or IBM i objects that changed, and the library if there is one>
- Tested with: <how many test cars, and how many gave the expected fee>
- Open questions: <anything the manager still has to decide. Write "none" if there is nothing.>

Rules:
- Keep the whole note under 12 lines.
- Use simple English and short sentences.
- Take the test results from the project files or from this chat. Never invent a result.
- Edit only docs/CHANGES.md. Do not change any source code.
