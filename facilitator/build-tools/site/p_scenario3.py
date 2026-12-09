"""Scenario 3: build the same rules in JavaScript."""
import lib
import prompts as P
from lib import (L, both, careful, code, do, hero, kbd, note, note_input, page, prompt, reveal, sources, step, steps, table, ul,
                 write_page, failing_count)
from urls import S, link


def build():
    f = "scenario-3-javascript.html"

    s1 = step(
        1, "Run the tests. They must fail.", 3,
        "<p>The folder <code>js</code> has a file of tests: <code>parkfee.test.js</code>. It holds " + str(lib.NCASES) + " checks. "
        "Each check gives a car, and the fee the RPG program charges for it. The JavaScript file does not exist yet, so the tests must fail.</p>"
        + do("Start a fresh chat. Click the <em>+</em> at the top of the chat.",
             "Change the mode to <em>Agent</em>. Click the mode list on the left of the chat box and choose <em>Agent</em>.",
             "Click <em>Permissions</em>. Only <em>Read</em> should be on. Bob then asks you before it saves a file or runs a command.",
             "Copy the prompt below and press Enter.")
        + prompt(P.S3_RUN_RED)
        + "<p>Bob asks to run a command. Read it. It must be <code>node --test</code>. Then click <em>Approve</em>. "
          "If a box says <em>I understand the risks</em>, read it, then click it.</p>",
        see="<p>Red text with the error <code>Cannot find module './parkfee.js'</code>. The summary says <code>fail 1</code>. "
            "It says 1 test because the file stopped before it could count the " + str(lib.NCASES) + " checks.</p>",
        stuck="<p><strong>Bob says <em>node: command not found</em>?</strong> Node.js is not installed. Go back to the "
              "<a href=\"" + lib.rel(f, "setup.html") + "\">setup check</a>, step 8.</p>"
              "<p><strong>You prefer to run it yourself?</strong> Open your own terminal, go to the <code>workshop-files</code> folder and type <code>node --test</code>.</p>",
    )

    s2 = step(
        2, "Ask Bob for a plan", 6,
        "<p>IBM says to plan before you write code. Plan mode can read your files and write Markdown files. It cannot change code.</p>"
        + do("Click the mode list and choose <em>Plan</em>.",
             "Copy the prompt below and press Enter.")
        + prompt(P.S3_PLAN)
        + do("Bob asks to use a skill or a subagent. Click <em>Approve</em>. Bob asks to save <code>docs/js-plan.md</code>. Click <em>Approve</em>.",
             "Bob may ask you questions. Answer in short words, or write <em>do what you recommend</em>.",
             "Open <code>docs/js-plan.md</code> and read it.")
        + "<p>A good plan:</p>"
        + ul("reads the tests first,",
             "makes one function, named <code>calculateParkingFee</code>,",
             "follows the code in the RPG, and not the old comments,",
             "runs <code>node --test</code> at the end."),
        see="<p>A file <code>docs/js-plan.md</code> with a short list of steps.</p>",
        stuck="<p><strong>The plan is very long?</strong> Tell Bob: <em>Make the plan shorter. Use at most 10 lines.</em></p>"
              "<p><strong>The plan says to install a package?</strong> Tell Bob: <em>No packages. Plain JavaScript only.</em></p>",
    )

    s3 = step(
        3, "Let Bob build it", 8,
        "<p>Now Bob writes the code. Plain words: Bob writes the JavaScript, runs the tests, reads the failures and fixes the code. "
        "You watch.</p>"
        + do("Click the mode list and choose <em>Agent</em>.",
             "Copy the prompt below and press Enter.")
        + prompt(P.S3_BUILD)
        + do("Bob asks to save <code>js/parkfee.js</code>. Check the file name. Then click <em>Save</em> or <em>Approve</em>.",
             "Bob asks to run <code>node --test</code>. Click <em>Approve</em>.",
             "A test fails? Bob reads the failure and fixes the file. This is normal. It can take two or three rounds.",
             "Bob asks to change <code>js/parkfee.test.js</code>? Click <em>Reject</em>. The tests are the rule book.")
        + careful("Do not let Bob change the tests",
                  "<p>If Bob changes a test to make it pass, the test says nothing any more. Tests are the proof that the new code does what the RPG does.</p>"),
        see="<p>A new file <code>js/parkfee.js</code>. At the end the test summary says <strong>tests " + str(lib.NCASES) + ", pass " + str(lib.NCASES)
            + ", fail 0</strong>. Bob writes a short summary of what it built.</p>",
        stuck="<p><strong>Tests still fail after three rounds?</strong> Look at the name of one failing test. It tells you the car. "
              "Ask Bob: <em>Test &lt;name&gt; fails. Show me the RPG lines for this case and fix the JavaScript.</em></p>"
              "<p><strong>Bob took the free time from the comments (90 minutes)?</strong> Tell Bob: <em>Follow the code, not the comments.</em></p>"
              "<p><strong>Stuck for more than 5 minutes?</strong> Ask your facilitator. They have a working file.</p>",
    )

    find_rows = [
        ["Free minutes at the start", f"line {L['free60']}", "the number <code>60</code>"],
        ["Price for each hour", f"line {L['mult20']}", "the number <code>20</code>"],
        ["Maximum fee", f"lines {L['comp200']} and {L['z200']}", "the number <code>200</code>"],
        ["Silver discount", f"lines {L['comps']} and {L['mult09']}", "the letter <code>'S'</code>"],
    ]
    s4 = step(
        4, "Find the rules in the JavaScript", 4,
        "<p>You do not need to know JavaScript. Look for numbers and words you know. Open <code>js/parkfee.js</code>. Click inside the file. "
        "Press " + kbd("Ctrl") + " + " + kbd("F") + " (Windows) or " + kbd("Command") + " + " + kbd("F") + " (Mac) to search.</p>"
        + table(["Rule", "In the RPG", "Search for"], find_rows, "Find these four rules", "is-plain is-top")
        + "<p>Did you find all four? Does the number match the RPG?</p>",
        see="<p>All four numbers are in the file. They are the same numbers as in the RPG lines.</p>"
            "<p>Bob may use other names, for example <code>MAX_FEE</code> or <code>freeMinutes</code>. That is fine.</p>",
    )

    cars = [(250, 800, "G"), (130, 0, "N"), (700, 0, "S")]
    res = [both(*c) for c in cars]
    car_rows = [[f"{c[0]}", f"{c[1]}", c[2], f"<strong>{r[0]}</strong>", f"{r[1]}"] for c, r in zip(cars, res)]
    s5 = step(
        5, "Try three cars", 3,
        "<p>Ask Bob to use the new function for three cars.</p>" + prompt(P.S3_TRY)
        + reveal("Show the numbers to check Bob's table",
                 table(["Minutes", "Receipt", "Member", "Fee", "Return code"], car_rows, "Three cars", "is-plain")
                 + "<p>These are the same numbers that the RPG gives. A computer ran both programs on each car to check this.</p>"),
        see="<p>A table with three rows. The second car is the driver from the story. She pays <strong>"
            + str(res[1][0]) + "</strong> baht.</p>",
        stuck="<p>Bob wants to create a file? Click <em>Reject</em>. Tell Bob: <em>No file. Use one node command.</em></p>",
    )

    fails = failing_count("fee > 200", "fee > 250")
    s6 = step(
        6, "Break it on purpose", 4,
        "<p>Tests are useful when something changes. Change the maximum fee and watch the tests react.</p>" + prompt(P.S3_BREAK)
        + "<p>Look at the names of the tests that fail. When you are done, tell Bob: "
          "<em>Change it back to 200 and run node --test.</em> You can also use the rollback button. Hover over your message and click it. "
          + link("rollback", "Rollback") + ".</p>",
        see="<p>Several tests turn red. Their names start with <em>Daily maximum</em> or <em>Members</em>. "
            "Those are the checks about the maximum fee. After you change it back, all " + str(lib.NCASES) + " pass again.</p>",
        skip=True,
    )

    map_rows = [
        ["Parameters in a list", f"line {L['plist']}", "The function gets its input as a list of values."],
        ["A switch (indicator) 90 for bad input", f"lines {L['chk_set90_a']}, {L['chk_set90_b']}, {L['goto']}", "An early <code>return</code> with the error code."],
        ["Compare, switch 41, then subtract", f"lines {L['comp41']}–{L['sub']}", "One short line: minutes to pay, never below zero."],
        ["Divide, keep the rest (MVR), add 1", f"lines {L['div']}–{L['add1']}", "One call that rounds up: <code>Math.ceil</code>."],
        ["Maximum fee with a switch", f"lines {L['comp200']}–{L['z200']}", "A normal <code>if</code>."],
        ["Fee 0.9 times, no rounding", f"line {L['mult09']}", "A normal calculation. The fee is always a multiple of 20, so the answer is always whole."],
    ]
    s7 = step(
        7, "What was hard to move?", 2,
        "<p>Ask Bob what it learned from the move.</p>" + prompt(P.S3_COMPARE)
        + reveal("Show what changes from RPG to JavaScript", table(["In the RPG", "Where", "In JavaScript"], map_rows, "RPG ideas and their JavaScript form", "is-plain is-top")),
        see="<p>Bob should say that numbered switches and jumps (GOTO) become normal <code>if</code> and <code>return</code>. "
            "It should also say the hour rule is easier in JavaScript.</p>",
        skip=True,
    )

    extra = (
        "<h2>If you finish early</h2>"
        '<div class="extra"><span class="callout-title">Check your JavaScript against the documents from Scenario 1</span>'
        + prompt(P.S3_CLOSE) + "</div>"
        '<div class="extra"><span class="callout-title">Make the RPG itself more modern</span>'
        "<p>IBM's package has a workflow named <em>RPG Modernization</em>. IBM says it turns fixed-format RPG into free-format RPG, "
        "and that it works in a Local workspace. Your facilitator tests this first, so ask before you start. "
        "Use a <strong>copy</strong> of the file. Do not use the original.</p>"
        + do("Copy <code>rpg/parkfee.rpgle</code> to a new file <code>rpg-copy/parkfee.rpgle</code>.",
             "Click <em>Start Workflow</em>, choose <em>Local</em>, and start <em>RPG Modernization</em>.",
             "Choose the copy. Answer Bob's questions. Read every change before you approve it.")
        + "</div>"
    )

    learn = note(
        "What you learned",
        "<ul>"
        "<li>Bob can write code in a modern language when you give it a clear goal and a plan.</li>"
        "<li>Tests are the safety net. They said the JavaScript does what the RPG does, for " + str(lib.NCASES) + " cars.</li>"
        "<li>Plan mode and Agent mode have different jobs. Plan first. Build second.</li>"
        "</ul>",
    )

    scope = note(
        "What this scenario is, and is not",
        "<p>IBM's package lists an <em>RPG Modernization</em> workflow. It changes fixed-format RPG into free-format RPG. "
        "IBM's package pages list no workflow that makes JavaScript. Here Bob uses its normal coding help in Plan and Agent modes. "
        "The tests keep the result honest.</p>"
        "<p>The JavaScript runs on your laptop. It does not touch the IBM i.</p>",
    )

    body = "".join([
        hero("3", "3", "Scenario 3: Build it in JavaScript",
             "Bob writes the same fee rules in JavaScript. Tests check that the answers match the RPG.",
             [("Time", "30 minutes"), ("Modes", "Agent, Plan, Agent"), ("Needs", "Node.js on your laptop"),
              ("Runs on", "Your laptop. Not on the IBM i.")]),
        scope,
        steps([s1, s2, s3, s4, s5, s6, s7]),
        learn,
        extra,
    ])
    srcs = sources(f, S("modes", "best", "quickstart", "auto", "rollback", "ctx", "pp_modes", "pp_workflows", "node_test", "node_cli",
                        "modernize_node", "rpg_arith", "rpg_mult"))
    write_page(f, page(f, "Scenario 3: Build it in JavaScript", "3", "3", body, has_ticks=True, srcs=srcs,
                       desc="Ask Bob to write the RPG fee rules in JavaScript, and use tests to check the result.",
                       short="Scenario 3: Build it in JavaScript"))
