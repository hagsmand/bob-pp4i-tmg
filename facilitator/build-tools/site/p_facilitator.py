"""Facilitator pages: guide, answers, sources."""
import html
import os

import lib
import prompts as P
import urls
from lib import (AGENDA, careful, check_item, checks, code, do, hero, kbd, note, page, prompt, reveal, sources,
                 step, table, ul, write_page)
from urls import S, link, U

kit = lib.kit
REF = os.path.join(lib.MASTER, "reference")


def ref(name):
    return open(os.path.join(REF, name), encoding="ascii").read()


def render_section():
    url = lib.kit.MCP_URL
    base = url[: -len("/mcp")]
    return "".join([
        "<h2>The tool server on Render</h2>",
        "<p>Lab 2 uses an MCP server that runs on the internet, so nobody has to install Node.js for it. The code is in the public repository, "
        "in the folder <code>mcp-server</code>. The file <code>render.yaml</code> in the main folder tells Render how to run it. "
        "It runs on a free web service. It has no database, no secrets and no packages. The data in it is made up.</p>",
        "<h3>Deploy (one time, about 10 minutes)</h3>",
        '<ol class="do">'
        "<li>Sign in to " + link("render_dashboard", "Render") + " with the account that should own the server.</li>"
        "<li>Click <em>New</em>, then <em>Blueprint</em>. Connect your GitHub account and pick the repository <code>bob-pp4i-tmg</code>.</li>"
        "<li>Give the Blueprint a name. Keep the branch <code>main</code>. Keep the path <code>render.yaml</code>.</li>"
        "<li>Render shows what it will make: one web service named <code>bob-mall-tariff</code>, plan <em>Free</em>, region <em>Singapore</em>. Click <em>Deploy Blueprint</em>.</li>"
        "<li>Wait for the status <em>Live</em> on the service page. The first build takes a few minutes.</li>"
        "<li>Open the address of the service, with <code>/health</code> at the end. It must say <code>ok</code>.</li>"
        "</ol>",
        "<p>Facts about Render, from its own pages: a Blueprint is a <code>render.yaml</code> file in the root of the repository (" + link("render_blueprint", "Blueprints") + "). "
        "A web service must listen on the port in the <code>PORT</code> setting (" + link("render_web", "Web services") + "), and the server does. "
        "The address of a service is built from its name: <code>name.onrender.com</code>.</p>",
        careful("The address must be exactly this one",
                "<p>The workshop pages and the practice folder use <code>" + base + "</code>. If Render says that name is taken, it gives another name or adds letters. "
                "Then change the address in one place: the variable <code>MCP_URL</code> near the top of <code>facilitator/build-tools/kit.py</code>, and the line <code>name:</code> in <code>render.yaml</code>. "
                "Then run <code>python3 -I facilitator/build-tools/kit.py build .</code>, <code>python3 -I facilitator/build-tools/kit.py verify .</code> and "
                "<code>python3 -I facilitator/build-tools/site/build.py</code>, and push.</p>"),
        "<h3>Check it works (do this from the room network)</h3>",
        table(["Check", "Do this", "Expect"],
              [["Health", "Open <code>" + base + "/health</code> in a browser.", "The word <code>ok</code>. After a sleep it can take up to a minute."],
               ["The MCP endpoint", "In a terminal: <code>curl -s -X POST " + url + " -H 'Content-Type: application/json' -d '{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"tools/list\"}'</code>",
                "JSON that lists <code>get_tariff</code> and <code>official_fee</code>."],
               ["One fee", "Ask the tool for 130 minutes, no receipt, member N. In Bob, use the prompt of Lab 2 step 4.", "<code>{\"fee\":20,\"returnCode\":\"0\"}</code>."],
               ["In Bob", "Put the text of the answer sheet in <code>.bob/mcp.json</code>. Open <em>Bob Settings</em>, <em>MCP</em>.", "<code>mall-tariff</code> with a green dot and two tools."]],
              "Checks of the tool server", "is-plain is-top"),
        "<h3>What the free plan means</h3>",
        ul("<strong>It sleeps.</strong> Render spins a free web service down after 15 minutes without traffic. It wakes on the next request and this takes about a minute (" + link("render_free", "Free instances") + "). "
           "Wake it yourself 5 minutes before the workshop, and tell people the first visit can be slow.",
           "<strong>Hours.</strong> A free workspace gets 750 free instance hours a month. One service that runs all month uses about 744, so use this workspace for little else, or use a paid plan for the event week.",
           "<strong>For a safer day:</strong> in the Render dashboard, change the compute plan of the service to a paid one for the day, then back. A paid service does not sleep.",
           "<strong>Nobody can change the tariff.</strong> The server takes no writes. It reads no files and calls no other servers. The web address is open to anyone who knows it, and the data is made up.",
           "<strong>Logs.</strong> The dashboard shows the logs of the service. They show requests, not the content of prompts."),
        "<h3>Update the server later</h3>",
        "<p>Change <code>mcp-server/server.js</code>, run <code>python3 -I facilitator/build-tools/kit.py verify .</code>, commit and push to <code>main</code>. "
        "The Blueprint has <code>autoDeployTrigger: commit</code>, so Render deploys the new version on its own.</p>",
    ])



def guide():
    f = "facilitator/index.html"

    timing_rows = [
        ["0:00", "Welcome and story", "10", "Read the story aloud. Show the board. Do the five rules.", "Do not explain AI. Keep it short."],
        ["0:10", "Setup check", "10", "Walk step by step. Walk the room.", "The slowest laptop sets the pace. Fix connection problems at once."],
        ["0:20", "Lab 1", "30", "Steps 1\u20136 for all. Step 3 and 7 can go.", "The workflow in step 5 takes minutes. Use the wait for step 3 and to ask what people see."],
        ["0:50", "Break", "5", "Real break.", "Slow people catch up."],
        ["0:55", "Lab 2", "25", "Steps 1\u20137. Step 1 (the MCP address) is the one to watch.", "Open the health address on the projector 5 minutes before, so the free server is awake. Many people at once are fine for such a small server."],
        ["1:20", "Lab 3", "30", "Steps 1\u20137 for all. Steps 8 and 9 can go.", "Steps 3 and 4 (move, then see red and green tests) are the heart of the lab. Step 6 (npm install) can be slow: ask people to start it early."],
        ["1:50", "Wrap-up", "5", "Habits, safe use, next step.", "Point to the safe-use table."],
        ["1:55", "Spare time", "5", "Questions. Catch-up.", ""],
    ]
    total = sum(int(r[2]) for r in timing_rows)
    assert total == 120, total
    assert [a[0] for a in AGENDA] == [r[0] for r in timing_rows], "agenda times differ"

    prep_rows = [
        ["One week before", 'Send the <a href="../before.html">Before the workshop</a> page. Ask for the IBMid, plan and install to be done two days before.', "You"],
        ["One week before", "IBM i 7.4 or newer: PTF group SF99704 at level 13 or higher, SSH running, users allowed. Labs 1 and 2 need the connection. Lab 3 runs on the laptops. "
                            "The IBM i compilers are needed only for the optional extra at the end of Lab 3.", "IBM i admin"],
        ["One week before", "Network: all addresses on the IBM firewall page, over HTTPS, and SSH to the test IBM i. Also <code>bob-mall-tariff.onrender.com</code> (the tool server, Lab 2) and <code>registry.npmjs.org</code> (Lab 3).", "Network team"],
        ["One week before", "Deploy the tool server on Render and write down its address. See the section <em>The tool server on Render</em> below. Check <code>.bob/mcp.json</code> in the practice folder uses that address.", "You"],
        ["Two days before", "Run the <strong>whole</strong> workshop on a laptop like the group's laptops, with a user like theirs. "
                            "Time every step of Lab 3, and note how long <code>npm install</code> takes on the network of the room. Write down how many Bobcoins one run used.", "You"],
        ["Two days before", "Check the Bob release notes (changelog). Check each screen name used on these pages.", "You"],
        ["One day before", "Test the zip file and that Node.js 22.12 or newer works on one laptop of each kind (Lab 3 only). Open the MCP settings once and connect <code>mall-tariff</code> from the room network. Open <code>/health</code> in a browser of the room. Run <code>npm install</code> in a copy of the <code>web</code> folder to warm the npm cache, and to check the network allows <code>registry.npmjs.org</code>.", "You"],
        ["On the day", "Come 30 minutes early. Connect a laptop. Have a spare laptop and a printed copy of the answer sheet.", "You"],
    ]

    risks = table(
        ["What can go wrong", "What to do"],
        [
            ["A laptop cannot connect to the IBM i.", "Most often SSH is off or the user is not allowed. Read the <em>Code for IBM i</em> output channel. "
             "IBM says the package needs a live IBM i connection, so there is no offline mode. The participant sits with a neighbor."],
            ["The MCP server shows a red dot or times out (Lab 2 step 1).", "The free Render server sleeps after 15 minutes without traffic and needs about a minute to wake. "
             "Ask the person to open <code>/health</code> in a browser, wait for <code>ok</code>, then restart the server in Bob. "
             "A blocked network is the other cause: test the address from the room. The answer sheet has the exact text to paste."],
            ["The tool server on Render is down or suspended.", "Look at the Render dashboard: the Events and Logs tabs. Free services stop when the 750 free hours of the month are used, or after a failed deploy. "
             "Plan B: the same file runs on a laptop that has Node.js. Run <code>node mcp-server/server.js --http</code>, and give people the laptop's address and port in <code>.bob/mcp.json</code>."],
            ["Bob does not use the tool, or says it has none.", "Start a new task. A new task loads the tools again. Check that the server is on and the tool is not switched off."],
            ["<code>npm install</code> is slow or fails (Lab 3 step 6).", "It needs the npm registry and about 20 packages. Many people at once on one network is slow. "
             "A proxy can block it. Warm the cache the day before. Keep a copy of a finished <code>web/node_modules</code> on a USB stick, and the finished <code>web</code> folder from the reference files."],
            ["Bob writes the page with another tool or style (Lab 3 step 6).", "Bob may run <code>npm create vite</code>, which asks questions, or choose TypeScript or Tailwind. "
             "The prompt forbids it. If it happens, say <em>Do not use npm create. Write the files yourself.</em> and reject the command."],
            ["Bob adds a package such as jest, express or cors.", "Reject it. The rules file and the prompts say: no package that I did not ask for. Packages are code from the internet. This is a safe-use moment: ask the group why it matters."],
            ["The tests do not fail in step 3 (the numbers are already right).", "Bob may use the tariff or the comments at the top of the RPG (90 and 250) instead of the code (60 and 200). "
             "Then the move is not faithful. Ask Bob: <em>Which numbers did you use, and where are they in the RPG code?</em> That is a real finding. "
             "For the demo you can ask Bob to change the two numbers to 60 and 200, as the program does."],
            ["The test shows another number of failures than the page says.", "Bob wrote the test, so check the wanted values first. Compare them with the answer sheet. "
             "A wrong wanted value in the test is the usual cause."],
            ["Bob changes more than two numbers in step 4.", "Do not approve. This is a good moment to show the group: say <em>Too much. Change only the numbers that differ from the tariff.</em> Or use rollback."],
            ["Port 3001 or 5173 is busy, or the page says the service does not answer (Lab 3 steps 5 and 7).", "Another program uses the port, or the service is not running. Each program needs its own terminal. "
             "The proxy in <code>web/vite.config.js</code> sends <code>/api</code> to port 3001, so the service must use that port."],
            ["Bob does not ask before it saves or runs, or asks for everything.", "IBM says permissions belong to one task, and a new task starts with the default from "
             "<em>Settings, Tool Auto-approval</em>. Ask each person to look at <em>Permissions</em> at the start of every task."],
            ["A participant wants to use real company source.", "Say no for today. Show the safe-use table. Offer to talk after the workshop."],
            ["A screen looks different from the pages.", "Bob changes often. The check date is on every page. Tell people to look for the same words, not the same place."],
            ["Bobcoins run out.", "Trial and Pro plans include 50 Bobcoins a month, Pro+ 180 and Ultra 1000. We do not know how many this workshop uses. "
             "Measure it in your dry run: hover over the gauge in the top-right corner of the Bob panel."],
            ["A question you cannot answer about price or data.", "Do not guess. Write it down. Send it to IBM. Say so to the group."],
        ],
        "Risks and what to do", "is-plain is-top")

    unknown = note(
        "What the IBM pages do not say",
        "<p>Tell the customer these points honestly. IBM's pages do not state them, so we cannot.</p>" + ul(
            "<strong>Anything about LANSA.</strong> No IBM page we read names LANSA. Bob works on IBM i source code: RPG, CL, DDS, SQL and COBOL. "
            "This workshop makes no claim about code that is written in other tools.",
            "<strong>That the labs run as written.</strong> We read the IBM documents. We checked the files with our own programs: the RPG text, the official tariff server "
            "and the three-line fix agree on all test cases, the MCP server answers a client correctly, and the reference Node.js service and React page pass the tests and build. We could not run Bob or an IBM i here. "
            "Run all three labs once, on the same kind of laptop and network, before the day.",
            "<strong>What Bob writes in Lab 3.</strong> Bob is not the same every time. The reference service and page were checked by us, but Bob writes its own version, "
            "so the text will differ. The prompts name the files, the packages and the port so that the result is close, and the tests in the lab say pass or fail. "
            "Bob may also choose other tools (TypeScript, a test package). The risk table says what to do.",
            "<strong>The optional IBM i build.</strong> The extra at the end of Lab 3 compiles the RPG with the project action. The RPG was never compiled on an IBM i by us. "
            "Try it once if you plan to show it.",
            "<strong>Whether the IBM i modes load <code>AGENTS.md</code> or <code>.bob/rules</code> from a local folder.</strong> IBM's pages say <code>AGENTS.md</code> is read from "
            "QSYS or the IFS. The practice folder has the same text in both <code>AGENTS.md</code> and <code>.bob/rules</code>, and the labs do not depend on it.",
            "<strong>Whether Bob reaches the tool server on Render.</strong> We checked the server with curl and with the official MCP software development kit over HTTP, from our side. We have not run Bob against it. "
            "The settings use the form that IBM shows on its MCP page (<code>type</code> <code>streamable-http</code> and <code>url</code>). Bob may differ, and your network may block <code>onrender.com</code>. Test it from the room.",
            "<strong>The exact screens for MCP, modes and skills.</strong> IBM's general pages describe them. The Premium Package pages do not say whether the IBM i modes use project MCP settings. "
            "Check in the dry run that Bob in <em>IBM i Developer</em> mode sees the <code>mall-tariff</code> tools.",
            "<strong>Answers to the FAQ about training and storing data.</strong> The FAQ page shows the questions, but its answers load on demand "
            "and we could not read them. Ask IBM for the written answers before real code is used.",
            "<strong>Time a run takes.</strong> The times on these pages are our plan. Replace them with your dry-run times.",
        ),
    )

    prep = table(["When", "What", "Who"], prep_rows, "Preparation plan", "is-plain is-top")
    ibm_fit = note(
        "The simple message for the customer",
        "<p>Keep it to this: <em>You keep the way you work today. Bob is an extra helper for the IBM i source code. It can read and explain code, "
        "plan and make changes, build on your IBM i, and run tests, and you approve each step. You can teach it your rules, give it your tools and set the roles.</em></p>"
        "<p>If someone asks about LANSA, say what you know: <em>IBM's pages describe Bob for RPG, CL, DDS, SQL and COBOL on IBM i. "
        "They do not say anything about LANSA. We will not claim it.</em> Then offer to look at the RPG that the team keeps by hand.</p>",
    )

    body = "".join([
        hero("F", "staff", "Facilitator guide",
             "The plan, the risks and the facts on one page. Read it with the answer sheet. Facts about Bob come from IBM pages. The plan and the tips are our own advice.",
             [("Group", "Developers who do not read RPG and are new to AI editors"), ("Length", "2 hours"),
              ("Group size", "Our advice: up to 12 people for one facilitator. Add a helper for more."),
              ("Needs", "A test IBM i 7.4, laptops with Bob and the internet, Node.js 22.12 or newer for Lab 3, the tool server on Render")]),
        careful("Rules for the facilitator",
                "<p>Use a test system and the practice files. Never let real source or customer data into the room. "
                "Never promise anything about price, data handling or LANSA that you cannot show on an IBM page.</p>"),
        "<h2>Plan for the two hours</h2>",
        table(["Start", "Part", "Minutes", "What to do", "Watch for"], timing_rows, "Timing plan", "is-plain is-top"),
        '<p class="small">Total: ' + str(total) + " minutes. Steps marked <em>Can skip if late</em>: Lab 1 steps 3 and 7, Lab 3 steps 8 and 9. "
        "If you are 10 minutes late, skip those.</p>",
        "<h2>The idea of the day</h2>",
        ul("<strong>Nobody reads RPG.</strong> People read Bob's results: a report, a table, a diff, a test result. The program is a thing to fix, not a thing to learn.",
           "<strong>Lab 1</strong> shows what Bob is: modes, rules, a slash command and a workflow, and it finds the problem.",
           "<strong>Lab 2</strong> shows how a team makes Bob its own: an MCP tool, a custom mode and a skill.",
           "<strong>Lab 3</strong> shows modernization: Bob plans the move of the old RPG program to a Node.js service and a React page, writes the tests first, moves the rules, fixes the old mistake and makes a page. The RPG is never changed."),
        "<h2>If a part runs late</h2>",
        ul("Late at the break: in Lab 1 skip steps 3 and 7.",
           "Late after Lab 2: skip step 7 (the skill) and the step 8 in Lab 3 that uses it. Step 8 only works after step 7.",
           "Lab 3 is the part to protect. It is the one the customer wants to see most: old code in, a working web page out."),
        "<h2>Handing out the material</h2>",
        ul("Give participants every file <strong>except</strong> the folder <code>facilitator</code>. That folder holds the answer sheet and the reference files.",
           "Participants need the pages in the main folder and the file <code>files/workshop-files.zip</code>. Their pages never link to the facilitator folder, and the zip has no answers.",
           "You can read the pages from a local folder with no internet. Bob, and the links to IBM, need the internet.",
           "To change a page, edit the files in <code>facilitator/build-tools/site</code>. Then run <code>python3 -I facilitator/build-tools/site/build.py</code> from the main folder. "
           "It rebuilds every page and checks the links, the step minutes and the prompts. It needs Python 3 and Node.js.",
           "To rebuild the practice files and the zip, run <code>python3 -I facilitator/build-tools/kit.py build .</code>. "
           "Run the same command with <code>verify .</code> to test the RPG, the tariff server, the three-line fix, the reference Node.js service and the other reference files. Add <code>web</code> at the end (<code>verify . web</code>) to also run <code>npm install</code> and the Vite build of the React page. That needs the internet."),
        render_section(),
        "<h2>Preparation</h2>", prep,
        "<h2>The message for the customer</h2>", ibm_fit,
        "<h2>What can go wrong</h2>", risks,
        unknown,
        "<h2>Talking points</h2>",
        ul("Bob is a helper. The developer decides. Say it three times.",
           "Show the <em>Approve</em> click as a moment to think, not as a nuisance.",
           "When Bob is wrong, show the group. This is a good moment, not a bad one.",
           "The old comment said 90 free minutes and 250 baht. The code does 60 and 200. Ask: how many programs in your own system look like this?",
           "Lab 2 step 6: the auditor mode cannot edit, because it has no edit tool. This is how a team makes Bob safe."),
        '<p><a href="answers.html">Open the answer sheet</a> or <a href="sources.html">see the official sources</a>.</p>',
    ])
    srcs = sources(f, S("pp_prereq", "pp_overview", "pp_workflows", "pp_tools", "pp_security", "mcp_bob", "mcp_transports", "custom_modes", "skills", "firewall", "pricing", "bobcoins", "changelog",
                        "render_free", "render_blueprint", "render_spec", "render_web", "render_node", "render_regions", "render_dashboard", "repo_server"))
    write_page(f, page(f, "Facilitator guide", "F", "staff", body, desc="Plan, risks and facts for the facilitator.", srcs=srcs, short="Facilitator guide"))


def answers():
    f = "facilitator/answers.html"
    rpg_now = kit.Interp(lib.RPG.lines)
    fixed_lines, changed = kit.apply_fix(lib.RPG.lines)
    rpg_fixed = kit.Interp(fixed_lines)
    cars = kit.TEST_CARS
    official = kit.official_via_server(cars)

    # Lab 1/2: the two differences
    c_free = lib.L["c_free"]
    diff_rows = [
        ["Free minutes", "90 (line %d, and the sign)" % c_free, "60 (line %d)" % lib.L["free60"], "No"],
        ["Maximum fee", "250 (line %d, and the sign)" % lib.L["c_max"], "200 (lines %d and %d)" % (lib.L["comp200"], lib.L["z200"]), "No"],
        ["Receipt bonus 500 baht", "120 more minutes", "120 more minutes", "Yes"],
        ["Receipt bonus 2000 baht", "240 more minutes instead of 120", "240 more minutes instead of 120", "Yes"],
        ["Gold member", "60 more minutes", "60 more minutes", "Yes"],
        ["Price", "20 baht for each started hour", "20 baht for each started hour", "Yes"],
        ["Silver member", "10 percent off, after the maximum", "10 percent off, after the maximum", "Yes"],
        ["Bad input", "Minutes below 0 or a member code other than N, S or G is an error", "Same. A small letter g is also an error.", "Yes"],
    ]
    diff_html = table(["Rule", "Official tariff (MCP tool)", "What the program does", "Same?"], diff_rows,
                      "The two differences that Bob should find", "is-plain is-top")

    story_now = rpg_now.run(130, 0, "N")
    story_off = official[0][0]
    story_text = (
        "<p>The driver parked 130 minutes, without a receipt, member code N.</p>"
        "<ul><li>The program gives <strong>%d baht</strong>: it counts 60 free minutes, so 70 minutes are charged, which is 2 started hours.</li>"
        "<li>The official tariff gives <strong>%d baht</strong>: 90 free minutes, so 40 minutes are charged, which is 1 started hour.</li></ul>"
        "<p>So <strong>the driver is right</strong>, if the sign at the gate is the tariff. The program is wrong. "
        "The workshop story says the sign is the tariff, and the <code>mall-tariff</code> tool says the same.</p>" % (story_now[0], story_off))

    # the test table
    rows = []
    for (m, r, mem), o in zip(cars, official):
        n = rpg_now.run(m, r, mem)
        fx = rpg_fixed.run(m, r, mem)
        assert fx == o
        rows.append([str(m), "%g" % r, mem, "%d / %s" % o, "%d / %s" % n, "PASS" if n == o else "<strong>FAIL</strong>", "PASS"])
    fails = sum(1 for (m, r, mem), o in zip(cars, official) if rpg_now.run(m, r, mem) != o)
    assert fails == 5, fails
    test_html = table(["Minutes", "Receipt", "Member", "Wanted (fee / code)", "RPG now (fee / code)", "Step 3: after the move", "Step 4: after the fix"], rows,
                      "The test cars. Fee and return code.", "is-plain")

    # the three changed lines
    chg_rows = []
    for n in changed:
        chg_rows.append([str(n), "<code>%s</code>" % html.escape(lib.RPG.lines[n - 1].rstrip()), "<code>%s</code>" % html.escape(fixed_lines[n - 1].rstrip())])
    chg_html = table(["Line", "Now", "After the fix"], chg_rows, "The three RPG lines that hold the numbers 60, 200 and 200 (now, and as the tariff wants them)", "is-plain")

    # a full cross-check table with all official cases
    case_rows = []
    for g, m, r, mem, fee, code_, why in kit.OFFICIAL_CASES:
        now = rpg_now.run(m, r, mem)
        case_rows.append("<tr><td>%s</td><td class=\"n\">%s</td><td class=\"n\">%g</td><td>%s</td><td class=\"n\"><b>%d</b></td><td><b>%s</b></td>"
                         "<td class=\"n\">%d / %s</td><td>%s</td></tr>" % (html.escape(g), m, r, html.escape(mem), fee, code_, now[0], now[1], html.escape(why)))
    case_table = (
        '<div class="scroll" tabindex="0" role="region" aria-label="All official cases"><table class="tbl is-top"><caption>All '
        + str(len(kit.OFFICIAL_CASES)) + " official cases. The wanted fee was worked out by hand. The tariff server and the fixed RPG agree on every one. "
        "The column <em>Program now</em> shows what the unfixed program gives.</caption>"
        '<thead><tr><th scope="col">Group</th><th scope="col">Minutes</th><th scope="col">Receipt</th><th scope="col">Member</th>'
        '<th scope="col">Fee</th><th scope="col">Code</th><th scope="col">Program now (fee / code)</th><th scope="col">Why</th></tr></thead><tbody>'
        + "".join(case_rows) + "</tbody></table></div>")

    body = "".join([
        hero("F", "staff", "Answer sheet",
             "What Bob should find and do, the numbers to check, and the files to paste when someone is stuck. Keep this page to yourself until the end.",
             [("Program", "PARKFEE, %d lines" % lib.L["total"]), ("Test cars", str(len(cars))), ("Checked by", "Our own run of the RPG text, the tariff server and the fix")]),
        careful("How these numbers were checked",
                "<p>We could not compile the RPG or the CL program here, because there is no IBM i, and we could not run Bob. We checked in other ways. "
                "A small program that follows the RPG lines one by one gave the fee for 32 hand-worked cars. The official tariff server gave the fee for 24 other hand-worked cars. "
                "We applied the three-line fix to the RPG text and ran it against the 24 cars: all agree with the tariff. The server also answered a client that speaks MCP correctly. "
                "The reference Node.js service gives the same fee as the tariff for all 24 cars. Its 7 tests pass, and fail for 5 cars when the RPG numbers are used. "
                "The React page installs, builds with Vite and shows the right fee in a browser. If a result differs on your side, tell us.</p>"),

        "<h2>Lab 1: what Bob should find</h2>",
        "<p>Step 5 (Business Rules Extraction): a report with the rules of the program in business words and one to three diagrams. "
        "Most likely it lists <strong>60</strong> free minutes and a maximum of <strong>200</strong>. The old comments at the top of the program say 90 and 250. "
        "If the report says 90 and 250, Bob used the comments. Both outcomes are useful.</p>",
        "<h2>Lab 2: the comparison table</h2>", diff_html,
        "<h2>Lab 2: the driver's car</h2>", story_text,
        "<h2>Lab 2: the three auditor cars</h2>",
        "<p>Step 6 asks the <code>official_fee</code> tool for three cars. Expected: <strong>0</strong> (90 minutes, N), <strong>198</strong> (700 minutes, S), "
        "<strong>0</strong> (250 minutes, receipt 800, G).</p>",

        "<h2>Lab 3: what Bob should do</h2>",
        "<p>The aim is not that Bob writes the same text as our reference files. The aim is that the <strong>order</strong> is right and the <strong>results</strong> are right.</p>",
        table(["Step", "What should happen", "Check"],
              [["1 Plan", "A file <code>docs/move-plan.md</code> with a table of rules, a list of files and an order of work. No code. The RPG is not changed.",
                "The table shows <strong>two</strong> rules that are not the same: free minutes (60 or 90) and maximum fee (200 or 250)."],
               ["2 Tests first", "<code>api/package.json</code> and <code>api/test/fee.test.js</code>. No <code>fee.js</code>. <code>npm test</code> fails with <em>Cannot find module</em>.",
                "Wanted fees: 20, 0, 20, 198, 225, 0, and code E for member X."],
               ["3 Move", "<code>api/fee.js</code> with the numbers of the program. <code>npm test</code>: <strong>5 fail, 2 pass</strong>.",
                "Failing cars: 130 N (wanted 20, got 40), 90 N, 700 S, 1440 S, 250 with receipt 800 G. Passing: 91 N and the bad member X."],
               ["4 Fix", "Two numbers change in <code>fee.js</code>: free minutes 60 to 90, maximum fee 200 to 250. <code>npm test</code>: <strong>7 pass</strong>.",
                "A diff of two number lines (and maybe a comment). Nothing else."],
               ["5 Service", "<code>api/server.js</code> on port 3001. <code>/api/fee?minutes=130&amp;receipt=0&amp;member=N</code> gives <code>{\"fee\":20,\"returnCode\":\"0\"}</code>.",
                "Bad input gives status 400, other paths 404."],
               ["6 Page", "A <code>web</code> folder with 4 packages, a Vite config with a proxy for <code>/api</code> to port 3001, and a React form.",
                "<code>npm install</code> works. No TypeScript, no extra packages."],
               ["7 Try", "<code>npm run dev</code>. Page on <code>http://localhost:5173</code>.",
                "130 minutes No card: <strong>20 baht</strong>. 700 minutes Silver: <strong>198</strong>. 250 minutes, receipt 800, Gold: <strong>Free</strong>."],
               ["8 Note", "<code>docs/CHANGES.md</code>, under 12 lines, in the format of the skill.",
                "Says 7 cars, 7 as expected. Says the RPG is not changed. The date is real."]],
              "Lab 3: what Bob should do at each step", "is-plain is-top"),
        "<p>If a participant sees another number of failures in step 3, check the wanted values in Bob's tests first, then the numbers in <code>fee.js</code>. "
        "If all 7 tests already pass in step 3, Bob used the tariff or the comments (90 and 250) instead of the code. See the risk table in the guide.</p>",
        "<h2>Lab 3: the test cars</h2>",
        "<p>The tests use these %d cars. The wanted values come from the tool. The column <em>RPG now</em> shows what the old program gives. "
        "A move that copies the RPG exactly fails %d cars.</p>" % (len(cars), fails), test_html,
        "<p>The three lines of the RPG that the numbers come from, for the facilitator only. Nobody changes the RPG in this lab. The comments at lines %d and %d already say 90 and 250.</p>" % (lib.L["c_free"], lib.L["c_max"]),
        chg_html,

        "<h2>All official cases</h2>", case_table,

        "<h2>Files to paste when someone is stuck</h2>",
        "<p>Give these only after 5 minutes. They are also in the folder <code>facilitator/master/reference</code>.</p>",
        "<h3>.bob/mcp.json (Lab 2, step 1)</h3>", "<p>The address is the one of the tool server on Render. If it differs from yours, change it here and on the Lab 2 page.</p>", code(ref("mcp.json"), copy=True),
        "<h3>.bob/custom_modes.yaml (Lab 2, step 5)</h3>", code(ref("custom_modes.yaml"), copy=True),
        "<h3>.bob/skills/change-note/SKILL.md (Lab 2, step 7)</h3>", code(ref("change-note-SKILL.md"), copy=True),
        "<h3>api/fee.js (Lab 3, step 4: this is the fixed version)</h3>", code(ref(os.path.join("modern", "api", "fee.js")), copy=True),
        "<h3>api/test/fee.test.js (Lab 3, step 2)</h3>", code(ref(os.path.join("modern", "api", "test", "fee.test.js")), copy=True),
        "<h3>api/server.js (Lab 3, step 5)</h3>", code(ref(os.path.join("modern", "api", "server.js")), copy=True),
        "<h3>api/package.json</h3>", code(ref(os.path.join("modern", "api", "package.json")), copy=True),
        "<h3>web/package.json (Lab 3, step 6)</h3>", code(ref(os.path.join("modern", "web", "package.json")), copy=True),
        "<h3>web/vite.config.js</h3>", code(ref(os.path.join("modern", "web", "vite.config.js")), copy=True),
        "<h3>web/index.html</h3>", code(ref(os.path.join("modern", "web", "index.html")), copy=True),
        "<h3>web/src/main.jsx</h3>", code(ref(os.path.join("modern", "web", "src", "main.jsx")), copy=True),
        "<h3>web/src/App.jsx</h3>", code(ref(os.path.join("modern", "web", "src", "App.jsx")), copy=True),
        "<h3>web/src/App.css</h3>", code(ref(os.path.join("modern", "web", "src", "App.css")), copy=True),
        "<h3>.vscode/actions.json (in the practice folder, for the optional IBM i build)</h3>", code(open(os.path.join(lib.MASTER, "workshop-files", ".vscode", "actions.json"), encoding="ascii").read(), copy=True),
    ])
    srcs = sources(f, S("pp_tools", "modes", "pp_modes", "node_test", "vite", "react_learn", "mcp_life", "mcp_tools", "mcp_bob", "custom_modes", "skills"))
    write_page(f, page(f, "Answer sheet", "F", "staff", body, desc="Answers, numbers and reference files for the facilitator.", srcs=srcs, short="Answer sheet"))


def source_list():
    f = "facilitator/sources.html"
    groups = [
        ("IBM Bob Premium Package for i", ["pp_overview", "pp_prereq", "pp_modes", "pp_workspaces", "pp_understand", "pp_tools", "pp_skills",
                                           "pp_slash", "pp_workflows", "pp_rag", "pp_settings", "pp_security", "pp_trouble", "pkg_index"]),
        ("IBM Bob (general)", ["welcome", "install", "quickstart", "best", "chat", "modes", "custom_modes", "rules", "skills", "tut_skills", "auto", "rollback", "ctx", "prompts", "diagrams",
                               "start_project", "sec_gen", "residency", "telemetry", "bobcoins", "signin", "firewall", "proxy",
                               "faq", "changelog", "bobignore", "pricing", "ibm_product"]),
        ("IBM announcements", ["blog_ann", "blog_ibmi", "blog_3m"]),
        ("IBM i 7.4 documents", ["cl_wrkptfgrp", "cl_strtcpsvr", "cl_crtlib", "cl_crtbndcl", "cl_call", "cl_callsubr", "cl_chgvar", "cl_sndpgmmsg", "cl_crtbndrpg"]),
        ("Tools that Bob uses (open source and Node.js)", ["cfi_quickstart", "cfi_deploy", "cfi_actions", "cfi_compile", "cfi_terminals", "node_releases", "nodejs",
                                                          "mermaid_live", "yt_playlist"]),
        ("MCP and IBM i tools", ["mcp_what", "mcp_bob", "tut_mcp", "mcp_life", "mcp_transports", "mcp_tools", "ibmi_mcp"]),
    ]
    out = []
    for g, keys in groups:
        lis = "".join(f'<li><a href="{U[k][0]}">{html.escape(U[k][1])}</a></li>' for k in keys)
        out.append(f"<h2>{g}</h2><ul>{lis}</ul>")

    claims = table(
        ["What the pages say", "Where it comes from"],
        [
            ["The package needs IBM i 7.4 or higher. On 7.4, Db2 PTF group SF99704 must be at level 13 or higher.", link("pp_prereq", "Prerequisites")],
            ["SSH must run on the IBM i. 5733-SC1 gives SSH support. User QSSHD must be enabled.", link("pp_prereq", "Prerequisites")],
            ["Windows x64 and macOS ARM64 (Apple silicon) are supported. Windows ARM64, macOS Intel and Linux may work but are not supported.", link("pp_prereq", "Prerequisites")],
            ["Bob IDE 2.0.0 or higher and extension 1.0.0 or higher.", link("pp_prereq", "Prerequisites")],
            ["The package needs an active subscription for Bob and for the package. It is an add-on to a paid plan. Trial base plans cannot use add-ons.", link("blog_ann", "Launch post") + " and " + link("pp_prereq", "Prerequisites")],
            ["The IBM i Developer mode knows OPM RPG (RPG II, III, 400), ILE RPG, SQL, CL, DDS and COBOL.", link("pp_modes", "Modes")],
            ["Workflows: RPG Modernization, Business Rules Extraction, RPGUnit Test Plan Creation, RPGUnit Test Suite Implementation and SQL Index Strategy Advisor.", link("pp_workflows", "Workflows")],
            ["Business Rules Extraction reads RPG II, RPG III, RPG/400, RPGLE and SQLRPGLE. It works in a local, IFS or library list workspace and writes a report with up to 3 Mermaid diagrams.", link("pp_workflows", "Workflows")],
            ["Most IBM i workflows show up only when Bob is connected to an IBM i.", link("pp_workflows", "Workflows")],
            ["The package connects to the IBM i through Code for IBM i, over SSH.", link("pp_overview", "Overview")],
            ["Slash commands: /init, /erd, /review_SQL, /review_rpg.", link("pp_slash", "Slash commands")],
            ["Modes: Agent, Plan and Ask are built in. Ask has no edit tool. Plan can edit Markdown and text files only. IBM i Developer has read, edit, execute, mcp, todo, subtask and skill.", link("modes", "Modes") + " and " + link("pp_modes", "IBM i modes")],
            ["In IBM i Developer mode Bob adds the connection details to every task: host, user, OS version, CCSID, current library and library list.", link("pp_modes", "IBM i modes")],
            ["Custom modes: name, slug, role, tool groups (read, edit, execute, mcp, skill, workflow, todo, subtask, subagent, mode). A slug uses letters, numbers and hyphens.", link("custom_modes", "Custom modes")],
            ["Skills: a folder with SKILL.md in .bob/skills (project) or ~/.bob/skills (global). The description tells Bob when to use it.", link("skills", "Skills")],
            ["MCP: project settings in .bob/mcp.json. STDIO servers use command and args. Tools are auto-approved only if you set it.", link("mcp_bob", "MCP in Bob")],
            ["Bob supports MCP protocol versions 2025-11-25, 2025-06-18, 2025-03-26, 2024-11-05 and 2024-10-07.", link("mcp_what", "Understanding MCP")],
            ["Build tools: get_compile_actions and execute_compile_action use the actions from .vscode/actions.json. Other tools run CL commands and change the library list.", link("pp_tools", "Tools")],
            ["Deploy copies the workspace to a folder on the IBM i. Methods: Working Changes, Staged Changes, All, Changes, Compare. Actions can set deployFirst.", link("cfi_deploy", "Code for IBM i: Deploy") + " and " + link("cfi_actions", "Actions")],
            ["Whatever the user profile can do on the IBM i, Bob can do too. Use least privilege.", link("pp_security", "Security guidelines")],
            ["Auto-approve of Edit and Execute is high risk.", link("auto", "Auto-approve")],
            ["Telemetry does not collect your code or prompts. You can turn telemetry off in settings.", link("telemetry", "Telemetry data")],
            ["Regions: US East, Europe and Japan. Some account and billing data stays in US East.", link("residency", "Data residency")],
            ["The IBM i package costs $40 a month on top of a base plan. Prices are indicative.", link("pricing", "Pricing")],
        ],
        "What we used from IBM, and where", "is-plain is-top")

    body = "".join([
        hero("F", "staff", "Official sources",
             f"Every fact about Bob on these pages comes from the pages listed here. We opened each one on {lib.SITE_DATE}.",
             [("Checked on", lib.SITE_DATE), ("Rule", "No claim about Bob without an IBM page")]),
        careful("Check again before the day",
                "<p>IBM changes Bob often. The changelog lists new versions. Open the main links again two days before the workshop. "
                "If a page says something different from our pages, trust IBM and tell us.</p>"),
        "<h2>Facts and where they come from</h2>", claims,
        "".join(out),
        note("Why some links go to other sites",
             "<p>The package uses open source tools (Code for IBM i and others) and the team needs Node.js. For those we link to their own documents. "
             "The IBM i 7.4 links go to IBM Documentation. Some IBM Documentation pages do not open from a script. They do open in a browser.</p>"),
    ])
    write_page(f, page(f, "Official sources", "F", "staff", body, desc="Every IBM page used to make the workshop.", short="Official sources"))


def build():
    guide()
    answers()
    source_list()
