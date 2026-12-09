"""Facilitator pages: guide, answers, sources."""
import html
import lib
import prompts as P
import urls
from lib import (L, AGENDA, CASES, careful, check_item, checks, code, do, hero, kbd, note, page, prompt, reveal, rules_table, sources,
                 step, table, trace, ul, write_page, both, failing_count, snippet)
from urls import S, link, U


def guide():
    f = "facilitator/index.html"

    timing_rows = [
        ["0:00", "Welcome and story", "10", "Read the story aloud. Show the board. Do the five rules.", "Do not explain AI. Keep it short."],
        ["0:10", "Setup check", "10", "Walk step by step. Walk the room.", "The slowest laptop sets the pace. Fix connection problems at once."],
        ["0:20", "Scenario 1", "30", "Steps 1–5 for all. Step 6–7 are optional.", "Bob's document takes 1–3 minutes. Use the wait to ask what people see."],
        ["0:50", "Break", "5", "Real break.", "Slow people catch up."],
        ["0:55", "Scenario 2", "25", "Steps 1–5. Steps 6–7 are optional.", "Step 5 is the heart of the workshop. Protect its time."],
        ["1:20", "Scenario 3", "30", "Steps 1–5 for all. Steps 6–7 are optional.", "Bob may need 2–3 rounds to pass all tests. Do not rush it."],
        ["1:50", "Wrap-up", "5", "Habits, safe use, next step.", "Point to the safe-use table."],
        ["1:55", "Spare time", "5", "Questions. Catch-up.", ""],
    ]
    # check that the times add up and that the agenda on the site says the same
    total = sum(int(r[2]) for r in timing_rows)
    assert total == 120, total
    assert [a[0] for a in AGENDA] == [r[0] for r in timing_rows], "agenda times differ"

    prep_rows = [
        ["One week before", 'Send the <a href="../before.html">Before the workshop</a> page. Ask for the IBMid, plan and install to be done two days before.', "You"],
        ["One week before", "Check IBM i 7.4: PTF group SF99704 at level 13 or higher, SSH running, users allowed, a library for each person.", "IBM i admin"],
        ["One week before", "Network: all addresses on the IBM firewall page, over HTTPS, and SSH to the test IBM i.", "Network team"],
        ["Two days before", "Run the full dry run on a laptop that looks like the group's laptops. Time every step. Write down your own times, and how many Bobcoins one person used.", "You"],
        ["Two days before", "Check the new Bob release notes (changelog). Check each screen name used on these pages.", "You"],
        ["One day before", "Test the zip file, and that Node.js 22 or newer works on one laptop of each kind.", "You"],
        ["On the day", "Come 30 minutes early. Connect a laptop. Have a spare laptop and a printed copy of the answer sheet.", "You"],
    ]

    risks = table(
        ["What can go wrong", "What to do"],
        [
            ["A laptop cannot connect to the IBM i.", "Most often SSH is off or the user is not allowed. Read the <em>Code for IBM i</em> output channel. "
             "Fallback: the participant sits with a neighbor. IBM says the package needs a live IBM i connection, so there is no offline mode."],
            ["Bob is slow or asks too many questions.", "Tell people to answer <em>do what you recommend</em>. Tell them to start a new chat if Bob loops."],
            ["Bob does not ask before it reads or saves, or asks for everything.", "IBM says permissions belong to one task, and a new chat starts with the default from "
             "<em>Settings, Tool Auto-approval</em>. Ask each person to look at <em>Permissions</em> at the start of every chat."],
            ["Bob writes a different file name or saves into the wrong folder.", "Ask for a re-save with the right name. Check the <em>Changed files</em> list."],
            ["A participant wants to use real company source.", "Say no for today. Show the safe-use table. Offer to talk after the workshop."],
            ["A screen looks different from the pages.", "Bob changes often. The check date is on every page. Tell people to look for the same words, not the same place. Tell the group what you see."],
            ["Bobcoins run out.", "Trial and Pro plans include 50 Bobcoins a month, Pro+ 180 and Ultra 1000. We do not know how many this workshop uses. "
             "Measure it in the dry run: hover over the gauge in the top-right corner of the Bob panel. IBM bills extra use at $0.50 a Bobcoin, only if an admin turns on overage."],
            ["Mermaid diagrams do not draw.", "Use the Mermaid Live Editor link. Use the extra prompt on the Scenario 1 page."],
            ["Tests do not pass in Scenario 3.", "Check that Bob did not change the test file. Give the answer file from the answer sheet page only as a last step, after 5 minutes."],
            ["A question you cannot answer about price or data.", "Do not guess. Write it down. Send it to IBM. Say so to the group."],
        ],
        "Risks and what to do", "is-plain is-top")

    unknown = note(
        "What the IBM pages do not say",
        "<p>Tell the customer these points honestly. IBM's pages do not state them, so we cannot.</p>" + ul(
            "<strong>Anything about LANSA.</strong> No IBM page we read names LANSA. Bob works on IBM i source code: RPG, CL, DDS, SQL and COBOL. "
            "This workshop makes no claim about code that is written in other tools.",
            "<strong>A workflow that makes JavaScript.</strong> The package lists five workflows, and none of them makes JavaScript. "
            "Scenario 3 uses Bob's general coding help. The tests are what make it trustworthy.",
            "<strong>Answers to the FAQ about training and storing data.</strong> The FAQ page shows the questions, but its answers load on demand "
            "and we could not read them. We read the telemetry page and the data residency page. Ask IBM for the written answers before real code is used.",
            "<strong>Whether the package is okay for IBM i 7.4 at every PTF level.</strong> IBM names SF99704 level 13 or higher. "
            "We have not run Bob on your system.",
            "<strong>Exact screen words.</strong> We read the documents. We did not run the product for this workshop. Do the dry run.",
            "<strong>Time a run takes.</strong> The times on these pages are our plan. Replace them with your dry-run times.",
        ),
    )

    prep = table(["When", "What", "Who"], prep_rows, "Preparation plan", "is-plain is-top")
    ibm_fit = note(
        "The simple message for the customer",
        "<p>Keep it to this: <em>You keep the way you work today. Bob is an extra helper for the RPG source code on your IBM i. "
        "It reads, explains and documents code, and it can help you build new code next to it.</em></p>"
        "<p>If someone asks about LANSA, say what you know: <em>IBM's pages describe Bob for RPG, CL, DDS, SQL and COBOL on IBM i. "
        "They do not say anything about LANSA. We will not claim it.</em> Then offer to look at the RPG that the team keeps by hand.</p>",
    )

    body = "".join([
        hero("F", "staff", "Facilitator guide",
             "The plan, the risks and the facts on one page. Read it with the answer sheet. Facts about Bob come from IBM pages. The plan and the tips are our own advice.",
             [("Group", "New to modern tools and AI editors"), ("Length", "2 hours"),
              ("Group size", "Our advice: up to 12 people for one facilitator. Add a helper for more."),
              ("Needs", "A test IBM i 7.4, laptops with Bob, Node.js")]),
        careful("Rules for the facilitator",
                "<p>Use a test system and the practice files. Never let real source or customer data into the room. "
                "Never promise anything about price, data handling or LANSA that you cannot show on an IBM page.</p>"),
        "<h2>Plan for the two hours</h2>",
        table(["Start", "Part", "Minutes", "What to do", "Watch for"], timing_rows, "Timing plan", "is-plain is-top"),
        '<p class="small">Total: ' + str(total) + " minutes. Steps marked <em>Can skip if late</em> on the pages: Scenario 1 steps 6 and 7, Scenario 2 steps 6 and 7, "
        "Scenario 3 steps 6 and 7. If you are 10 minutes late, skip those.</p>",
        "<h2>If a part runs late</h2>",
        ul("Late at the first break: skip Scenario 1 step 6 and 7.",
           "Late after Scenario 2: skip steps 6 and 7 and go straight on.",
           "Scenario 3 is the part to protect. It is the one the customer wants to see most."),
        "<h2>Handing out the material</h2>",
        ul("Give participants every file <strong>except</strong> the folder <code>facilitator</code>. That folder holds the answer sheet and the working JavaScript.",
           "Participants need the pages in the main folder and the file <code>files/workshop-files.zip</code>. Their pages never link to the facilitator folder, and the zip has no answer file.",
           "You can read the pages from a local folder with no internet. Bob, and the links to IBM, need the internet.",
           "To change a page, edit the files in <code>facilitator/build-tools/site</code>. Then run <code>python3 -I facilitator/build-tools/site/build.py</code> from the main folder. "
           "It rebuilds every page and checks the links, the step minutes and the prompts. It needs Python 3 and Node.js.",
           "To rebuild the practice files and the zip, run <code>python3 -I facilitator/build-tools/kit.py build . facilitator/build-tools/snippets</code>. "
           "Run the same command with <code>verify .</code> to test the RPG and the JavaScript against all " + str(lib.NCASES) + " checks."),
        "<h2>Preparation</h2>", prep,
        "<h2>The message for the customer</h2>", ibm_fit,
        "<h2>What can go wrong</h2>", risks,
        unknown,
        "<h2>Talking points</h2>",
        ul("Bob is a helper. The developer decides. Say it three times.",
           "Show the <em>Approve</em> click as a moment to think, not as a nuisance.",
           "When Bob is wrong, show the group. This is a good moment, not a bad one.",
           "The old comment said 90 free minutes and 250 baht. The code does 60 and 200. Ask: how many programs in your own system look like this?"),
        '<p><a href="answers.html">Open the answer sheet</a> or <a href="sources.html">see the official sources</a>.</p>',
    ])
    srcs = sources(f, S("pp_prereq", "pp_overview", "pp_workflows", "pp_security", "firewall", "pricing", "bobcoins", "changelog"))
    write_page(f, page(f, "Facilitator guide", "F", "staff", body, desc="Plan, risks and facts for the facilitator.", srcs=srcs, short="Facilitator guide"))


def answers():
    f = "facilitator/answers.html"
    ref_js = open(lib.MASTER + "/parkfee.js", encoding="ascii").read()
    cases_html = snippet("cases-facilitator.html")
    case_table = (
        '<div class="scroll" tabindex="0" role="region" aria-label="All checks"><table class="tbl is-top"><caption>All '
        + str(lib.NCASES) + " checks. The expected fee and code come from the rules, and both the RPG text and the JavaScript were run against them.</caption>"
        '<thead><tr><th scope="col">#</th><th scope="col">Group</th><th scope="col">Minutes</th><th scope="col">Receipt</th><th scope="col">Member</th>'
        '<th scope="col">Fee</th><th scope="col">Code</th><th scope="col">Why</th></tr></thead><tbody>' + cases_html + "</tbody></table></div>")

    story = trace(130, 0, "N")
    v90 = lib.rpg_variant("60", "90", L["free60"])
    story_fix = v90.run(130, 0, "N")
    price25 = lib.rpg_variant("20", "25", L["mult20"])
    p480, p540, p600 = price25.run(480, 0, "N"), price25.run(540, 0, "N"), price25.run(600, 0, "N")

    story_text = (
        f"<p>The driver parked 130 minutes, without a receipt, member code N.</p>"
        f"<ul><li>Free minutes: 60 (line {L['free60']}), and not 90 as the comment and the sign say.</li>"
        f"<li>Minutes to pay for: 130 − 60 = {story['BILLM']}.</li>"
        f"<li>Hours: {story['BILLM']} ÷ 60 is {story['HOURS1']} hour and {story['REMN']} minutes over, so a second hour starts: {story['HOURS']} hours.</li>"
        f"<li>Fee: {story['HOURS']} × 20 = <strong>{story['FEE']}</strong> baht.</li></ul>"
        f"<p>If the free time were 90 minutes, the same car would pay <strong>{story_fix[0]}</strong> baht. "
        f"So <strong>the driver is right if the sign is right.</strong> The code gives one rule and the sign gives another. "
        f"Which one is right is a question for the car park manager. The workshop does not decide it.</p>")

    mut_rows = [
        ["Free minutes 60 → 90", failing_count("let freeMinutes = 60;", "let freeMinutes = 90;")],
        ["Price 20 → 25", failing_count("hours * 20", "hours * 25")],
        ["Maximum 200 → 250", failing_count("fee > 200", "fee > 250")],
        ["Round hours down, not up", failing_count("Math.ceil(", "Math.floor(")],
        ["Silver discount 10 → 20 percent", failing_count("(fee * 9) / 10", "(fee * 8) / 10")],
        ["Accept a small letter g", failing_count("member === 'N' || member === 'S' || member === 'G'", "['N','S','G'].includes(String(member).toUpperCase())")],
    ]
    mut_html = table(["If someone changes…", "…this many of the " + str(lib.NCASES) + " tests fail"], [[a, str(b)] for a, b in mut_rows],
                     "What the tests catch", "is-plain")

    body = "".join([
        hero("F", "staff", "Answer sheet",
             "What Bob should find, the numbers to check and a working JavaScript file. Keep this page to yourself until the end.",
             [("Program", "PARKFEE, " + str(L["total"]) + " lines"), ("Checks", str(lib.NCASES)), ("Checked by", "A run of the RPG text and of the JavaScript")]),
        careful("How these numbers were checked",
                "<p>We could not compile the RPG program here, because there is no IBM i. We checked the program in two other ways. "
                "First, a small program that follows the RPG lines one by one gave the fee for every check in the table. "
                "Second, the reference JavaScript passes all " + str(lib.NCASES) + " tests. The two agree on every case. "
                "Compile the RPG on your test IBM i once, before the day. If a result differs, tell us.</p>"),
        "<h2>What PARKFEE really does</h2>", rules_table(),
        "<h2>Scenario 2: the driver story</h2>", story_text,
        "<h2>Scenario 2: the two wrong comments</h2>",
        table(["Comment on line", "Says", "Code on line", "Does"],
              [[str(L["c_free"]), "First 90 minutes are free", str(L["free60"]), "60 free minutes"],
               [str(L["c_max"]), "Maximum fee 250 baht", f"{L['comp200']}, {L['z200']}", "Stops at 200 baht"]],
              "Two comments that are not true", "is-plain"),
        f"<p>Comment lines {L['c_rcpt']}–{L['c_mem']} do not give the amounts for the receipt bonus and the member discounts at all. "
        f"The change log has one line for each change, and only 2017 is about free time. Whether that was the change we cannot tell.</p>",
        "<h2>Scenario 2: the odd rules</h2>",
        ul(f"A small letter g is not accepted (lines {L['chk_ifne']}–{L['chk_set90_b']}). Fee 0, code E.",
           f"A receipt total below zero is not checked. It just gives no bonus. 100 minutes, receipt -50, member N: fee {both(100, -50, 'N')[0]}, code {both(100, -50, 'N')[1]}.",
           f"Silver gets a 10 percent discount after the maximum fee. 700 minutes, member S: {both(700, 0, 'S')[0]} baht, because 200 × 0.9 = 180.",
           "Receipt bonuses do not add up. A receipt of 2000 gives 240 more minutes, and not 360."),
        "<h2>Scenario 2: price 20 → 25</h2>",
        f"<p>Only line {L['mult20']} changes, and the comment on line {L['c_rate']}. The maximum fee 200 stays, but it is reached after 8 hours instead of 10. "
        f"Check: 480 minutes parked (7 hours to pay for) gives {p480[0]} baht with the new price. 540 minutes (8 hours to pay for) gives {p540[0]}, and 600 minutes gives {p600[0]}. "
        f"With a price of 25, a Silver car's discount gives 22.5 for one hour. The fee field has no decimals, so the RPG cuts it to a whole number. "
        f"(Try it with Bob: this is a good example of a hidden effect.)</p>",
        "<h2>Scenario 3: the tests</h2>",
        mut_html,
        "<h2>All checks</h2>", case_table,
        "<h2>Working JavaScript</h2>",
        "<p>Give this to someone who is stuck for more than 5 minutes. Save it as <code>js/parkfee.js</code>. "
        "Do not hand it out before. It is also in the folder <code>facilitator/master</code>.</p>",
        code(ref_js, copy=True),
    ])
    srcs = sources(f, S("rpg_calc", "rpg_comp", "rpg_sub", "rpg_div", "rpg_mvr", "rpg_mult", "rpg_ifxx", "node_test", "node_cli"))
    write_page(f, page(f, "Answer sheet", "F", "staff", body, desc="Answers, numbers and the working JavaScript for the facilitator.", srcs=srcs, short="Answer sheet"))


def source_list():
    f = "facilitator/sources.html"
    groups = [
        ("IBM Bob Premium Package for i", ["pp_overview", "pp_prereq", "pp_modes", "pp_workspaces", "pp_understand", "pp_tools", "pp_skills",
                                           "pp_slash", "pp_workflows", "pp_rag", "pp_settings", "pp_security", "pp_trouble", "pkg_index"]),
        ("IBM Bob (general)", ["welcome", "install", "quickstart", "best", "chat", "modes", "auto", "rollback", "ctx", "prompts", "diagrams",
                               "start_project", "modernize_node", "sec_gen", "residency", "telemetry", "bobcoins", "signin", "firewall", "proxy",
                               "faq", "changelog", "bobignore", "pricing", "ibm_product"]),
        ("IBM announcements", ["blog_ann", "blog_ibmi", "blog_3m"]),
        ("IBM i 7.4 documents", ["rpg_calc", "rpg_comp", "rpg_sub", "rpg_div", "rpg_mvr", "rpg_mult", "rpg_add", "rpg_move", "rpg_goto", "rpg_seton",
                                 "rpg_setoff", "rpg_plist", "rpg_exsr", "rpg_begsr", "rpg_endsr", "rpg_ifxx", "rpg_else", "rpg_andxx", "rpg_struct",
                                 "rpg_arith", "rpg_dspec", "rpg_lr", "rpg_return", "cl_wrkptfgrp", "cl_strtcpsvr", "cl_crtbndrpg", "cl_cpyfrmstmf"]),
        ("Tools that Bob uses (open source and Node.js)", ["cfi_quickstart", "cfi_compile", "node_test", "node_cli", "node_releases", "nodejs",
                                                          "mermaid_live", "vscode_nav", "yt_playlist"]),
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
