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


def guide():
    f = "facilitator/index.html"

    timing_rows = [
        ["0:00", "Welcome and story", "10", "Read the story aloud. Show the board. Do the five rules.", "Do not explain AI. Keep it short."],
        ["0:10", "Setup check", "10", "Walk step by step. Walk the room.", "The slowest laptop sets the pace. Fix connection problems at once."],
        ["0:20", "Lab 1", "30", "Steps 1\u20136 for all. Step 3 and 7 can go.", "The workflow in step 5 takes minutes. Use the wait for step 3 and to ask what people see."],
        ["0:50", "Break", "5", "Real break.", "Slow people catch up."],
        ["0:55", "Lab 2", "25", "Steps 1\u20137. Step 1 (the MCP file) is where laptops differ.", "Fix the path problems of step 1 first. Then everything else is quick."],
        ["1:20", "Lab 3", "30", "Steps 1\u20137 for all. Steps 8 and 9 can go.", "Step 5 (first build) is the heart of the workshop. Protect its time."],
        ["1:50", "Wrap-up", "5", "Habits, safe use, next step.", "Point to the safe-use table."],
        ["1:55", "Spare time", "5", "Questions. Catch-up.", ""],
    ]
    total = sum(int(r[2]) for r in timing_rows)
    assert total == 120, total
    assert [a[0] for a in AGENDA] == [r[0] for r in timing_rows], "agenda times differ"

    prep_rows = [
        ["One week before", 'Send the <a href="../before.html">Before the workshop</a> page. Ask for the IBMid, plan and install to be done two days before.', "You"],
        ["One week before", "IBM i 7.4 or newer: PTF group SF99704 at level 13 or higher, SSH running, users allowed. ILE RPG and ILE CL compilers installed. "
                            "A library name for each person (WS01, WS02 \u2026) and the right to create it, or the empty libraries made for them.", "IBM i admin"],
        ["One week before", "Network: all addresses on the IBM firewall page, over HTTPS, and SSH to the test IBM i.", "Network team"],
        ["Two days before", "Run the <strong>whole</strong> workshop on a laptop like the group's laptops, with a user like theirs. "
                            "Compile PARKFEE and PARKTEST on your test IBM i. Time every step. Write down how many Bobcoins one run used.", "You"],
        ["Two days before", "Check the Bob release notes (changelog). Check each screen name used on these pages.", "You"],
        ["One day before", "Test the zip file and that Node.js 22 or newer works on one laptop of each kind. Open the MCP settings once and connect <code>mall-tariff</code>.", "You"],
        ["On the day", "Come 30 minutes early. Connect a laptop. Have a spare laptop and a printed copy of the answer sheet.", "You"],
    ]

    risks = table(
        ["What can go wrong", "What to do"],
        [
            ["A laptop cannot connect to the IBM i.", "Most often SSH is off or the user is not allowed. Read the <em>Code for IBM i</em> output channel. "
             "IBM says the package needs a live IBM i connection, so there is no offline mode. The participant sits with a neighbor."],
            ["The MCP server shows a red dot (Lab 2 step 1).", "The path to <code>server.js</code> is wrong in almost every case. Use <em>Copy Path</em>. "
             "On Windows write <code>\\\\</code> or <code>/</code>. Then press restart. Check <code>node --version</code>. The answer sheet has the exact text to paste."],
            ["Bob does not use the tool, or says it has none.", "Start a new task. A new task loads the tools again. Check that the server is on and the tool is not switched off."],
            ["A participant cannot create a library (Lab 3 step 1).", "Make the library for them. Ask Bob only to set it as current library. Or use the shared library and give each person a different object name."],
            ["The build fails (Lab 3 step 5).", "Open the error with the participant. The common causes are: the library is not current, the compiler is not installed, or the file is not deployed. "
             "The page has a prompt that makes Bob explain the error."],
            ["PARKTEST gives no messages.", "Messages go to the external message queue, which shows in a 5250 session but not always in Bob's tool output. "
             "Use the extra prompt on the Lab 3 page (job log with SQL), or open a 5250 terminal from the status bar."],
            ["The test shows another number of FAILs than the page says.", "Bob wrote the test, so check the wanted values first. Compare them with the answer sheet. "
             "A wrong wanted value in the test is the usual cause."],
            ["Bob changes more than three lines of the RPG.", "Do not approve. This is a good moment to show the group: say <em>Too much. Change only the three lines.</em> Or use rollback."],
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
            "and the three-line fix agree on all test cases, and the MCP server answers a client correctly. We could not run Bob or an IBM i here. "
            "Compile PARKFEE and PARKTEST on 7.4 once, and run all three labs, before the day.",
            "<strong>The text of the CL test program.</strong> It follows the CL command pages, but nobody compiled it on an IBM i. Bob writes its own version in Lab 3, "
            "so the text may differ. The answer sheet has a reference version.",
            "<strong>Whether the IBM i modes load <code>AGENTS.md</code> or <code>.bob/rules</code> from a local folder.</strong> IBM's pages say <code>AGENTS.md</code> is read from "
            "QSYS or the IFS. The practice folder has the same text in both <code>AGENTS.md</code> and <code>.bob/rules</code>, and the labs do not depend on it.",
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
              ("Needs", "A test IBM i 7.4 with compilers, laptops with Bob, Node.js")]),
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
           "<strong>Lab 3</strong> shows the whole loop on a real IBM i: plan, change, deploy, build, test, document."),
        "<h2>If a part runs late</h2>",
        ul("Late at the break: in Lab 1 skip steps 3 and 7.",
           "Late after Lab 2: skip step 7 (the skill) and the step 8 in Lab 3 that uses it. Step 8 only works after step 7.",
           "Lab 3 is the part to protect. It is the one the customer wants to see most."),
        "<h2>Handing out the material</h2>",
        ul("Give participants every file <strong>except</strong> the folder <code>facilitator</code>. That folder holds the answer sheet and the reference files.",
           "Participants need the pages in the main folder and the file <code>files/workshop-files.zip</code>. Their pages never link to the facilitator folder, and the zip has no answers.",
           "You can read the pages from a local folder with no internet. Bob, and the links to IBM, need the internet.",
           "To change a page, edit the files in <code>facilitator/build-tools/site</code>. Then run <code>python3 -I facilitator/build-tools/site/build.py</code> from the main folder. "
           "It rebuilds every page and checks the links, the step minutes and the prompts. It needs Python 3 and Node.js.",
           "To rebuild the practice files and the zip, run <code>python3 -I facilitator/build-tools/kit.py build .</code>. "
           "Run the same command with <code>verify .</code> to test the RPG, the tariff server, the three-line fix and the reference files."),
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
    srcs = sources(f, S("pp_prereq", "pp_overview", "pp_workflows", "pp_tools", "pp_security", "mcp_bob", "custom_modes", "skills", "firewall", "pricing", "bobcoins", "changelog"))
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
    test_html = table(["Minutes", "Receipt", "Member", "Wanted (fee / code)", "Program now", "Before the fix", "After the fix"], rows,
                      "The test cars. Fee and return code.", "is-plain")

    # the three changed lines
    chg_rows = []
    for n in changed:
        chg_rows.append([str(n), "<code>%s</code>" % html.escape(lib.RPG.lines[n - 1].rstrip()), "<code>%s</code>" % html.escape(fixed_lines[n - 1].rstrip())])
    chg_html = table(["Line", "Now", "After the fix"], chg_rows, "The three lines that change (column positions stay the same)", "is-plain")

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
                "Compile PARKFEE and PARKTEST on your test IBM i before the day. If a result differs, tell us.</p>"),

        "<h2>Lab 1: what Bob should find</h2>",
        "<p>Step 5 (Business Rules Extraction): a report with the rules of the program in business words and one to three diagrams. "
        "Most likely it lists <strong>60</strong> free minutes and a maximum of <strong>200</strong>. The old comments at the top of the program say 90 and 250. "
        "If the report says 90 and 250, Bob used the comments. Both outcomes are useful.</p>",
        "<h2>Lab 2: the comparison table</h2>", diff_html,
        "<h2>Lab 2: the driver's car</h2>", story_text,
        "<h2>Lab 2: the three auditor cars</h2>",
        "<p>Step 6 asks the <code>official_fee</code> tool for three cars. Expected: <strong>0</strong> (90 minutes, N), <strong>198</strong> (700 minutes, S), "
        "<strong>0</strong> (250 minutes, receipt 800, G).</p>",

        "<h2>Lab 3: the plan</h2>",
        "<p>A good plan changes <strong>three lines</strong> of <code>rpg/parkfee.rpgle</code> and rebuilds one object, <code>PARKFEE</code>. "
        "It runs the test after the build. The three lines are:</p>", chg_html,
        "<p>The comments at lines %d and %d already say 90 free minutes and 250 baht. After the fix the code agrees with them. "
        "Bob may add a line to the change log at the top. That is fine. Any other change is not.</p>" % (lib.L["c_free"], lib.L["c_max"]),

        "<h2>Lab 3: the test</h2>",
        "<p>The test calls PARKFEE for %d cars. Before the fix, <strong>%d fail</strong> and %d pass. After the fix all %d pass. "
        "The wanted values come from the tool:</p>" % (len(cars), fails, len(cars) - fails, len(cars)), test_html,
        "<p>If a participant sees another number of FAILs, check the wanted values in Bob's test first. Bob may have got a wanted value wrong.</p>",
        "<h2>Lab 3: the change note</h2>",
        "<p>One note in <code>docs/CHANGES.md</code>, in the format of the skill, under 12 lines. It says 7 cars tested and 7 as expected. "
        "Check that the date is real and that the note does not claim anything Bob did not do.</p>",

        "<h2>All official cases</h2>", case_table,

        "<h2>Files to paste when someone is stuck</h2>",
        "<p>Give these only after 5 minutes. They are also in the folder <code>facilitator/master/reference</code>.</p>",
        "<h3>.bob/mcp.json (Lab 2, step 1)</h3>", code(ref("mcp.json"), copy=True),
        "<h3>.bob/custom_modes.yaml (Lab 2, step 5)</h3>", code(ref("custom_modes.yaml"), copy=True),
        "<h3>.bob/skills/change-note/SKILL.md (Lab 2, step 7)</h3>", code(ref("change-note-SKILL.md"), copy=True),
        "<h3>.vscode/actions.json (in the practice folder)</h3>", code(open(os.path.join(lib.MASTER, "workshop-files", ".vscode", "actions.json"), encoding="ascii").read(), copy=True),
        "<h3>cl/parktest.clle (Lab 3, step 4)</h3>",
        "<p>A reference version. The checks in <code>kit.py verify</code> make sure its variable types match the RPG parameters and its wanted values match the tariff. "
        "Nobody compiled it on an IBM i. The CL <code>CALL</code> command passes number constants as packed (15 5), which would break PARKFEE, "
        "so the program calls PARKFEE with variables of the same types as the RPG parameters.</p>",
        code(ref("parktest.clle"), copy=True),
    ])
    srcs = sources(f, S("pp_tools", "cl_call", "cl_callsubr", "cl_chgvar", "cl_sndpgmmsg", "cl_crtbndcl", "mcp_life", "mcp_tools", "mcp_bob", "custom_modes", "skills"))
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
