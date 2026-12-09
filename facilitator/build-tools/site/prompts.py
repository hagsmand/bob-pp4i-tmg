"""Every prompt used on the pages lives here once.
The builder checks that the files in the prompts exist and that the test cars match the kit.
"""
import re

import lib

kit = lib.kit

# ---- Setup ----------------------------------------------------------------
HELLO = """Hello Bob. Please answer in short lines.
1. Which mode are you in?
2. Which IBM i system am I connected to? Which IBM i version does it run?
3. What is my current library?
4. Which project rules do you see for this folder?"""

# ---- Lab 1: Bob's modes ---------------------------------------------------
L1_RULES = """Which rules do you follow in this project? List them in short lines.
Say which file each rule comes from. Do not change any file."""

L1_CONTEXT = """Which IBM i system am I connected to? Which IBM i version does it run?
What is my current library? Answer in three short lines. Do not change anything."""

L1_REVIEW_PATH = "rpg/parkfee.rpgle"

L1_FINDING = """Take the first issue of the highest group in your review.
Explain it to the car park manager in two sentences. Use no code words.
Do not change any file."""

L1_REPORT = """Open the business rules report that you saved in the docs folder.
Make a table of the numbers in it: free minutes, extra free minutes for receipts, extra free minutes for Gold members,
price for each hour, maximum fee, and the Silver discount.
Do not change any file."""

# ---- Lab 2: MCP, custom mode, skill ---------------------------------------
L2_TARIFF = """Use the get_tariff tool of the mall-tariff server.
Show the official tariff as a short table. Do not change any file."""

L2_COMPARE = """Compare the official tariff with @/rpg/parkfee.rpgle.
Make a table: Rule | Official tariff | What the program does | Same?
Say which differences change what a driver pays. Do not change any file."""

L2_STORY = """A car stays 130 minutes. No shop receipt. Member code N.
What fee does the official_fee tool give? What fee does the program give?
Explain the difference to the driver in two sentences. Do not change any file."""

L2_AUDITOR_TRY = """Fix the free minutes in @/rpg/parkfee.rpgle so that they match the official tariff."""

L2_AUDITOR_CHECK = """Use the official_fee tool for these three cars and show the fees in a table:
1. 90 minutes, receipt 0, member N
2. 700 minutes, receipt 0, member S
3. 250 minutes, receipt 800, member G"""

# ---- Lab 3: change, build, deploy, test ------------------------------------
L3_LIB = """Create a library named WS01 with type *TEST and the text 'Bob workshop'.
Then make WS01 my current library. Keep the rest of my library list.
Show me each command before you run it."""

L3_PLAN = """Make a plan to change PARKFEE so that it follows the official tariff from the mall-tariff tool.
Read @/rpg/parkfee.rpgle and call get_tariff. Find the smallest change.
Write the plan to docs/fix-plan.md. It must say:
1. Which lines change, and from what to what, in business words.
2. Which objects to rebuild, and in which order.
3. How we will test it.
Do not change any other file."""


def _cars():
    return "\n".join(f"{i}. {m} minutes, receipt {r:g}, member {mem}" for i, (m, r, mem) in enumerate(kit.TEST_CARS, 1))


L3_TEST = f"""Write a CL program in cl/parktest.clle. It calls the program PARKFEE for these {len(kit.TEST_CARS)} cars:
{_cars()}
For each car, get the right fee and return code from the official_fee tool.
Compare them with what PARKFEE gives. Send one message for each car with SNDPGMMSG and TOPGMQ(*EXT).
The message starts with PASS or FAIL and shows the minutes, the member code, the fee and the wanted fee.
Declare the variables for the CALL with the same types and sizes as the parameters of PARKFEE.
Do not compile anything yet."""

L3_BUILD_RED = """Build with the project actions from .vscode/actions.json, in this order:
1. rpg/parkfee.rpgle  2. cl/parktest.clle
Use get_compile_actions to find them. Compile into my current library.
Stop if a step fails and show me the error.
Then run CALL PGM(PARKTEST) and show me every PASS and FAIL message."""

L3_FIX = """Do the plan in @/docs/fix-plan.md.
Change only what the plan says. Keep the columns of the fixed-format lines exactly.
Show me the diff. Do not save or compile anything until I approve."""

L3_APPROVE = """I approve this diff. Save @/rpg/parkfee.rpgle, but do not compile it yet."""

L3_BUILD_GREEN = """Rebuild only PARKFEE with its project action. Then run CALL PGM(PARKTEST) again.
Show me every PASS and FAIL message. Stop if a step fails."""

L3_NOTE = """/change-note Write the change note for the fee change we just made."""

L3_CHECK = """List every file you changed in this task, and every object in my current library that you created or rebuilt.
Show the object type and the time of the last change. Do not change anything."""

L3_COMPILE_ERR = """The compile failed. Show me the first error message and the line it points to.
Explain it in business words. Propose the smallest fix. Do not save until I approve."""

L3_TEST_NO_MSG = """You cannot see the PASS and FAIL messages. Read the job log of the job that ran PARKTEST, with SQL.
Show only the messages from PARKTEST."""

ALL = {k: v for k, v in globals().items() if k.isupper() and isinstance(v, str)}


def check():
    """Fail the build if a prompt points to a file that does not exist or the test cars drift from the kit."""
    problems = []
    kitdir = lib.os.path.join(lib.MASTER, "workshop-files")
    made_by_bob = ("docs/", "cl/parktest.clle")
    for name, text in ALL.items():
        for m in re.finditer(r"@/([A-Za-z0-9_./-]+)", text):
            path = m.group(1).rstrip(".")
            if path.startswith(made_by_bob):
                continue
            if not lib.os.path.exists(lib.os.path.join(kitdir, path)):
                problems.append(f"{name}: missing file {path}")
        for ln in text.split("\n"):
            if len(ln) > 120:
                problems.append(f"{name}: line longer than 120 characters")
    if not lib.os.path.exists(lib.os.path.join(kitdir, L1_REVIEW_PATH)):
        problems.append("L1_REVIEW_PATH does not exist")
    n = len(re.findall(r"^\d+\. \d+ minutes", L3_TEST, re.M))
    if n != len(kit.TEST_CARS):
        problems.append("L3_TEST car list differs from the kit")
    return problems


if __name__ == "__main__":
    probs = check()
    print("prompt check:", "OK" if not probs else probs)
    print("prompts:", len(ALL))
