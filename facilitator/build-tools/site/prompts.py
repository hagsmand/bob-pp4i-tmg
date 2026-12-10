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

# ---- Lab 3: from RPG to Node.js and React ----------------------------------
L3_PLAN = """Plan how to move the program PARKFEE from RPG to Node.js and React.
Read @/rpg/parkfee.rpgle and call get_tariff.
Write the plan to docs/move-plan.md. It must have three parts:
1. A table of the rules: Rule | What the program does | What the official tariff says | Same?
2. The files to make: api/fee.js (the fee rules), api/server.js (a small web service on port 3001),
   api/test/fee.test.js (tests) and web/ (a React page).
3. The order of work: tests first, then the rules, then the service, then the page.
Do not write any code. Do not change any file except docs/move-plan.md."""


def _cars():
    return "\n".join(f"{i}. {m} minutes, receipt {r:g}, member {mem}" for i, (m, r, mem) in enumerate(kit.TEST_CARS, 1))


L3_TESTS = f"""Read @/docs/move-plan.md. Write the tests first.
Make api/package.json with "type": "module" and the script "test": "node --test". No packages.
Write api/test/fee.test.js with the Node.js test runner (node:test and node:assert/strict).
It imports {{ calculateFee }} from '../fee.js'. The function takes {{ minutes, receipt, member }}
and returns {{ fee, returnCode }}.
Test these {len(kit.TEST_CARS)} cars. Get the wanted fee and returnCode of each car from the official_fee tool.
A bad member code gives returnCode E.
{_cars()}
Do not write fee.js yet. Then run npm test in the api folder and show me the result."""

L3_MOVE = """Now write api/fee.js. Move the rules of @/rpg/parkfee.rpgle to Node.js.
Export calculateFee({ minutes, receipt, member }). It returns { fee, returnCode }.
Copy the program exactly as it is today. Use the numbers of the program, even where they differ from the tariff.
Do not fix anything yet. Bad input gives { fee: 0, returnCode: 'E' }, like the program.
Use ES modules and short comments in plain English. Do not install any package.
Then run npm test in the api folder and show me the result."""

L3_FIX = """Explain in two sentences, in business words, why the failing tests fail.
Then call get_tariff. Make the smallest change in @/api/fee.js so that the code follows the official tariff.
Show me the diff before you save. Then run npm test again."""

L3_SERVICE = """Write api/server.js. It is a small web service. Use the Node.js http module and calculateFee from @/api/fee.js.
No packages. GET /api/fee?minutes=130&receipt=0&member=N answers JSON like {"fee":20,"returnCode":"0"} with status 200.
Bad input answers {"fee":0,"returnCode":"E"} with status 400. Any other path answers status 404.
Use port 3001. Add the script "start": "node server.js" to api/package.json.
Do not start the service. I will start it."""

L3_WEB = """Make a React page for the fee service in the folder web/. Use Vite and plain JavaScript, not TypeScript.
Do not use npm create or any tool that asks questions. Write the files yourself:
web/package.json (only these packages: react, react-dom, vite, @vitejs/plugin-react; scripts dev and build),
web/vite.config.js (the react plugin, and a proxy that sends /api to http://localhost:3001),
web/index.html, web/src/main.jsx and web/src/App.jsx.
The page has a form: Minutes parked, Shop receipts (baht), Member (No card is N, Silver is S, Gold is G).
The button says Show my fee. It calls /api/fee and shows the fee in baht, or Free when the fee is 0.
When the answer is an error, it shows a short message in plain English.
Do not run npm install yet."""

L3_INSTALL = """Run npm install in the web folder. Show me the result. Do not start anything."""

L3_NOTE = """/change-note Write the change note for the move of PARKFEE to Node.js and React."""

L3_EXTRA_README = """Write docs/RUN.md. It says in five short steps how to start the service and the React page. Use simple English.
Do not change any other file."""

L3_EXTRA_BUILD = """Build @/rpg/parkfee.rpgle on the IBM i with its project action from .vscode/actions.json.
Use get_compile_actions to find it. Compile into my current library.
Show me each command before you run it. Stop if a step fails and show me the error."""

ALL = {k: v for k, v in globals().items() if k.isupper() and isinstance(v, str)}


def check():
    """Fail the build if a prompt points to a file that does not exist or the test cars drift from the kit."""
    problems = []
    kitdir = lib.os.path.join(lib.MASTER, "workshop-files")
    made_by_bob = ("docs/", "api/", "web/")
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
    n = len(re.findall(r"^\d+\. \d+ minutes", L3_TESTS, re.M))
    if n != len(kit.TEST_CARS):
        problems.append("L3_TESTS car list differs from the kit")
    return problems


if __name__ == "__main__":
    probs = check()
    print("prompt check:", "OK" if not probs else probs)
    print("prompts:", len(ALL))
