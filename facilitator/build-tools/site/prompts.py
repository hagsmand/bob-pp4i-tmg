"""Every prompt used on the pages lives here once.
The builder checks that file names and line numbers in these prompts match the real RPG file.
"""
import re
import lib

L = lib.L

HELLO = """Hello Bob. Please answer in short lines.
1. Which mode are you in?
2. Which IBM i system am I connected to? Which IBM i version does it run?
3. Which project rules do you see for this folder?"""

READ_ONE = """Open @/rpg/parkfee.rpgle.
In one sentence, what does this program do?
Do not change any file."""

S1_DESIGN = """Read @/rpg/parkfee.rpgle.
Create a detailed design document for this program. Include diagrams. Draw the diagrams with Mermaid.
Write the file to docs/parkfee-design.md.
Use simple English. Do not change any file in the rpg folder."""

S1_PREVIEW = """Show me a preview of docs/parkfee-design.md"""

S1_PREVIEW_REPORT = """Show me a preview of the business rules report that you saved in the docs folder."""

S2_OVERVIEW = """Explain @/rpg/parkfee.rpgle to a new team member.
Use simple English. Give me:
1. What the program does, in 3 sentences.
2. Its steps, in order.
3. Its inputs and its outputs.
Do not change any file."""

S2_LINES = f"""Look at @/rpg/parkfee.rpgle:{L['z0billm']}-{L['sub']}.
Explain each line in simple English.
What does the number 41 mean in these lines?
Do not change any file."""

S2_WALK = """A car stays 130 minutes. The driver has no shop receipt. The member code is N.
Walk through @/rpg/parkfee.rpgle step by step for this car.
After each step, show the value of each field that changed.
What fee does the driver pay?
Do not change any file."""

S2_COMPARE = f"""Compare the comments at the top of @/rpg/parkfee.rpgle (lines 1 to {L['hdr_end']}) with what the code really does.
Make a table with three columns: What the comment says | What the code does | Line in the code.
List every difference. List every rule that the comments do not mention.
Do not guess. If you are not sure, say so.
Do not change any file."""

S2_IMPACT = """The hourly price changes from 20 baht to 25 baht.
Which lines in @/rpg/parkfee.rpgle must change?
What else could be affected? Think about the maximum fee too.
Do not change any file."""

S2_REVIEW = "/review_rpg"

S3_RUN_RED = """Run node --test in the project folder and show me the result.
Do not change any file."""

S3_PLAN = """Make a plan to write the JavaScript file js/parkfee.js.
It must do the same work as the RPG program @/rpg/parkfee.rpgle.
The tests are in @/js/parkfee.test.js. Read them first. Do not change them.
Use plain JavaScript for Node.js. Do not install any package.
Follow what the code does, not what the comments say.
Save the plan in docs/js-plan.md."""

S3_BUILD = """Do the plan in @/docs/js-plan.md.
Write the file js/parkfee.js.
Then run node --test. If a test fails, fix js/parkfee.js and run the tests again.
Never change js/parkfee.test.js.
When all tests pass, tell me in 5 lines what you built."""

S3_TRY = """Use js/parkfee.js. Run calculateParkingFee for these three cars and show the results in a table:
1. 250 minutes, receipt 800, member G
2. 130 minutes, receipt 0, member N
3. 700 minutes, receipt 0, member S
Use a one-line node command. Do not create any file."""

S3_BREAK = """In js/parkfee.js, change the maximum fee from 200 to 250.
Run node --test. Tell me which tests fail and why."""

S3_COMPARE = """Compare @/rpg/parkfee.rpgle and @/js/parkfee.js.
In 6 lines, which parts of the RPG were hard to move to JavaScript? Explain in simple English.
Do not change any file."""

S1_FIX = """Check docs/parkfee-design.md against the code in @/rpg/parkfee.rpgle, line by line.
Where the document and the code disagree, trust the code. Fix the document.
Tell me what you changed, with line numbers from the code.
Do not change any file in the rpg folder."""

S1_DIAGRAM_FIX = """The Mermaid diagram in docs/parkfee-design.md does not draw.
Find the error and fix it. Tell me what was wrong."""

S2_ODD = """What does @/rpg/parkfee.rpgle do in these two cases?
1. The member code is a small letter g.
2. The receipt total is -50.
Show the lines of code that decide each case. Do not change any file."""

S3_CLOSE = """Compare the rules in @/js/parkfee.js with the business rules report in the docs folder.
Make a table: Rule | In the report | In the JavaScript | Same?
Tell me about every difference. Do not change any file."""

ALL = {k: v for k, v in globals().items() if k.isupper() and isinstance(v, str)}


def check():
    """Fail the build if a prompt points to a file or a line that does not exist."""
    problems = []
    kit = lib.os.path.join(lib.MASTER, "workshop-files")
    for name, text in ALL.items():
        for m in re.finditer(r"@/([A-Za-z0-9_./-]+)(?::(\d+)-(\d+))?", text):
            path = m.group(1).rstrip(".")
            if path.startswith("docs/") or path == "js/parkfee.js":
                continue  # made by Bob during the workshop
            full = lib.os.path.join(kit, path)
            if not lib.os.path.exists(full):
                problems.append(f"{name}: missing file {path}")
            elif m.group(2):
                n = len(open(full, encoding="ascii").read().split("\n")) - 1
                if int(m.group(3)) > n:
                    problems.append(f"{name}: line {m.group(3)} beyond end ({n})")
        for ln in text.split("\n"):
            if len(ln) > 120:
                problems.append(f"{name}: line longer than 120 characters")
    # the two RPG lines that S2_LINES points to must really be COMP and SUB
    a, b = lib.RPG.lines[L["z0billm"] - 1], lib.RPG.lines[L["sub"] - 1]
    if "BILLM" not in a or "SUB" not in b:
        problems.append("S2_LINES range does not cover the Z-ADD/COMP/SUB lines")
    return problems


if __name__ == "__main__":
    probs = check()
    print("prompt check:", "OK" if not probs else probs)
    print("prompts:", len(ALL))
