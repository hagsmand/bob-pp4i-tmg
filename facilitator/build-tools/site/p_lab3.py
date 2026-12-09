"""Lab 3: change, build, deploy, test."""
import os

import lib
import prompts as P
from lib import careful, code, do, hero, note, note_input, page, prompt, sources, step, steps, table, write_page
from urls import S, link

KIT_SRC = os.path.join(lib.TOOLS, "kit-src")


def build():
    f = "lab-3-build-deploy.html"
    actions = open(os.path.join(KIT_SRC, ".vscode", "actions.json"), encoding="ascii").read()
    n = len(lib.kit.TEST_CARS)

    s1 = step(
        1, "Make your own library", 3,
        "<p>Everything you build today goes into a library of your own, so you cannot break anyone else's work. "
        "Your facilitator gives you a name: <code>WS01</code>, <code>WS02</code> and so on. Replace <code>WS01</code> in the prompt with your name.</p>"
        "<p>Switch to <em>IBM i Developer</em> mode and start a new task.</p>" + prompt(P.L3_LIB)
        + do("Bob shows the first command. IBM says Bob writes commands with the library name in front, for example <code>QSYS/CRTLIB</code>. Read it. Click <em>Approve</em>.",
             "Bob shows a second step to set the current library. Read it. Click <em>Approve</em>.")
        + "<p>Bob has tools for this: one runs a CL command on the IBM i and one changes the library list. IBM says that whatever your user profile can do, Bob can do too.</p>",
        see="<p>Bob says the library exists and is now your current library. The <em>User Library List</em> view in the IBM i panel shows it.</p>",
        stuck="<p><strong>Not allowed to create a library?</strong> Tell your facilitator. The admin gives you the right, or makes the library for you. "
              "Then ask Bob only to make it your current library.</p>"
              "<p>CRTLIB is in " + link("cl_crtlib", "CRTLIB") + ".</p>",
    )

    s2 = step(
        2, "Deploy the folder to the IBM i", 3,
        "<p>Your files are on your laptop. The IBM i compiler reads files on the IBM i. <em>Deploy</em> copies your project folder to a folder on the IBM i. "
        "Code for IBM i does it. Bob uses the same function.</p>"
        + do("Look at the bottom bar of the window. Click the <em>Deploy</em> button.",
             "If it asks for a deploy location, accept the suggestion. It is a folder in your home directory on the IBM i.",
             "Choose the method <em>All</em>. IBM lists five methods. <em>Compare</em> uploads only the files that are different. Use it the next time.",
             "Open the <em>IFS Browser</em> in the IBM i panel. Find the deploy folder. Open it.")
        + note_input("deploy", "Deploy folder on the IBM i"),
        see="<p>A message that the files went to the IBM i. In the IFS Browser you see the same folders as in your project: <code>rpg</code>, <code>mcp</code>, <code>cl</code> and so on.</p>",
        stuck="<p>No <em>Deploy</em> button? It shows when a folder is open and you are connected. Connect first. Then reopen the folder.</p>"
              "<p>IBM's description is in " + link("cfi_deploy", "Code for IBM i: Local development and deploy") + ".</p>",
    )

    s3 = step(
        3, "Plan the fix with Plan mode", 4,
        "<p>You know the program and the tariff disagree. Do not let Bob change code yet. First make a plan, and read it.</p>"
        "<p>Switch to <em>Plan</em> mode and start a new task. Plan mode can use MCP tools, so Bob can call <code>get_tariff</code> again. "
        "IBM says Plan mode can only write Markdown and text files.</p>" + prompt(P.L3_PLAN)
        + do("Approve the use of the tool <code>get_tariff</code>.",
             "Read the plan in <code>docs/fix-plan.md</code>. It should be small.",
             "Check three things: <strong>which lines</strong> change, <strong>which objects</strong> are rebuilt, and <strong>how to test</strong>.")
        + note_input("plan", "How many lines does Bob plan to change"),
        see="<p>A short plan. It changes <strong>three lines</strong> in <code>rpg/parkfee.rpgle</code>: free minutes 60 to 90, and the maximum fee 200 to 250 in two places. "
            "It rebuilds one object, <code>PARKFEE</code>. It names a test.</p>"
            "<p>If the plan changes many lines, or other programs, ask Bob why. Small and exact is better.</p>",
        stuck="<p>Bob plans to rewrite the program? Reply: <em>No. Change only the numbers that differ from the official tariff.</em></p>",
    )

    s4 = step(
        4, "Let Bob write a test program", 4,
        "<p>Before you change the program, you want a test that can say <strong>PASS</strong> or <strong>FAIL</strong>. Bob writes it in CL, the control language of the IBM i. "
        "You do not read it. You check what it does.</p>"
        "<p>Switch to <em>IBM i Developer</em> mode. Start a new task.</p>" + prompt(P.L3_TEST)
        + do("Bob calls the <code>official_fee</code> tool for each car. Approve each use.",
             "Bob asks to save <code>cl/parktest.clle</code>. Check the file name and the folder. Approve.")
        + "<p>The wanted fee for each car comes from the tool. So the test does not copy a mistake from the program.</p>",
        see="<p>A new file <code>cl/parktest.clle</code>. Bob tells you the wanted fee for each of the " + str(n) + " cars.</p>"
            "<p>Check the wanted fees yourself: 130 minutes member N wants <strong>20</strong>. 90 minutes member N wants <strong>0</strong>. "
            "700 minutes member S wants <strong>198</strong>.</p>",
        stuck="<p>Bob compiles the program at once? Say: <em>Stop. Do not compile yet.</em> Then go on with the next step.</p>",
    )

    s5 = step(
        5, "Build and run: see the test fail", 5,
        "<p>Now Bob builds both objects with the <strong>project actions</strong>. These are build commands that live in your project, in <code>.vscode/actions.json</code>. "
        "Anyone who opens the project gets the same build. Look at them first.</p>"
        + code(actions)
        + "<p>The lines <code>deployFirst: true</code> mean that the project is deployed before every build. You do not have to click <em>Deploy</em> again.</p>"
        + prompt(P.L3_BUILD_RED)
        + do("Bob finds the actions with a tool. Approve.",
             "Bob builds <code>PARKFEE</code>, then <code>PARKTEST</code>. Approve each step. Read the result of each.",
             "Bob calls <code>PARKTEST</code> and shows the messages.")
        + note_input("red", "Number of FAIL messages"),
        see="<p>Both objects are built into your library. Then " + str(n) + " messages, one for each car. "
            "Expected: <strong>5 FAIL</strong> and <strong>2 PASS</strong>, and a last message that says 5 cars failed.</p>"
            "<p>The program is wrong in the way the driver said. Your test sees it. Nobody read one line of RPG.</p>",
        stuck="<p><strong>The build fails?</strong> Copy this prompt. Bob reads the error and explains it.</p>" + prompt(P.L3_COMPILE_ERR)
              + "<p><strong>Bob does not show the PASS and FAIL messages?</strong> The messages may go to the job log. Copy this prompt.</p>" + prompt(P.L3_TEST_NO_MSG)
              + "<p>The compile commands are in " + link("cl_crtbndcl", "CRTBNDCL") + ". Actions are in " + link("cfi_actions", "Code for IBM i: Actions") + ".</p>",
    )

    s6 = step(
        6, "Change the program, and read the diff", 4,
        "<p>Now make the change from your plan.</p>" + prompt(P.L3_FIX)
        + do("Bob shows a <em>diff</em>: the old lines and the new lines side by side.",
             "Check the diff like a manager. Is it <strong>three lines</strong>? Is it <strong>90</strong>, <strong>250</strong> and <strong>250</strong>? "
             "Bob may also add a line to the change log at the top. That is fine. Any other change is not.",
             "If the diff is right, copy this and send it.")
        + prompt(P.L3_APPROVE),
        see="<p>Bob saves the file and does not compile it. The Explorer shows <code>parkfee.rpgle</code> as changed.</p>",
        stuck="<p>The diff changes more than three lines? Do not approve. Say: <em>Too much. Change only the three lines in the plan.</em> "
              "Or use the <em>rollback</em> button. See " + link("rollback", "Rollback") + ".</p>",
    )

    s7 = step(
        7, "Build again and see the test pass", 3,
        "<p>Only <code>PARKFEE</code> changed, so only <code>PARKFEE</code> needs a new build.</p>" + prompt(P.L3_BUILD_GREEN)
        + do("Approve each step. Bob deploys, builds and runs the test.")
        + note_input("green", "Number of PASS messages"),
        see="<p><strong>" + str(n) + " PASS</strong> and a last message: <em>PARKTEST finished. Cars that failed: 000</em>.</p>"
            "<p>You changed a program on an IBM i, built it, deployed it and proved it with a test. You did all this by talking to Bob and reading its results.</p>",
        stuck="<p>Still FAIL? Do not go on. Copy the FAIL message to Bob and say: <em>Why does this car fail? Use the official_fee tool.</em></p>",
    )

    s8 = step(
        8, "Write the change note with your skill", 2,
        "<p>In Lab 2 you taught Bob a skill. Now use it. Type the name of the skill and the job. Copy this prompt.</p>" + prompt(P.L3_NOTE)
        + "<p>Bob uses your recipe. It writes the note in the format you set. It does not touch any code.</p>",
        see="<p>A new file <code>docs/CHANGES.md</code> with one note: a title, the date, the reason, what changed in business words, the objects rebuilt, "
            "and <strong>7 cars, 7 as expected</strong>. The note is under 12 lines.</p>",
        stuck="<p>Bob does not know <code>/change-note</code>? Check that the skill from Lab 2 is on, in <em>Bob Settings</em>, <em>Skills</em>. "
              "Or tell Bob: <em>Use the change-note skill.</em></p>",
        skip=True,
    )

    s9 = step(
        9, "Check what Bob did", 2,
        "<p>Last check. Ask Bob for a list of everything it touched.</p>" + prompt(P.L3_CHECK),
        see="<p>Files changed: <code>rpg/parkfee.rpgle</code>, <code>cl/parktest.clle</code>, <code>docs/fix-plan.md</code>, <code>docs/CHANGES.md</code>. "
            "Objects in your library: <code>PARKFEE</code> and <code>PARKTEST</code>. Nothing in other libraries.</p>",
        skip=True,
    )

    learn = note(
        "What you learned",
        "<ul>"
        "<li><strong>Plan, then change, then build, then test.</strong> Each step is small, and you approve it.</li>"
        "<li><strong>Deploy</strong> copies the project to the IBM i. <strong>Project actions</strong> make the build the same for everybody. Bob uses both.</li>"
        "<li>A <strong>test that gets its answers from a tool</strong> checks the program against the tariff, not against the program's own idea.</li>"
        "<li>Your <strong>skill</strong> and your <strong>rules</strong> kept the work in your team's format.</li>"
        "<li>You read <strong>diffs and results</strong>. You did not read code.</li>"
        "</ul>",
    )

    scope = careful(
        "Stay in your own library",
        "<p>Bob can compile and run on the IBM i. Do it only in your own library. Read every command before you approve it. "
        "IBM says that Edit and Execute are high risk and should never be auto-approved in production. "
        + link("auto", "Auto-approve") + ".</p>",
    )

    body = "".join([
        hero("3", "3", "Lab 3: Change, build, deploy, test",
             "Bob fixes the fee program so that it follows the official tariff. It builds on the IBM i, runs a test and writes the change note. You approve each step.",
             [("Time", "30 minutes"), ("Modes", "Plan, IBM i Developer"), ("Bob features", "Plan mode, compile and deploy tools, MCP, skill"),
              ("You do", "Read plans, diffs and results")]),
        scope,
        steps([s1, s2, s3, s4, s5, s6, s7, s8, s9]),
        learn,
    ])
    srcs = sources(f, S("pp_tools", "pp_modes", "pp_workspaces", "cfi_deploy", "cfi_actions", "cfi_compile", "cl_crtlib", "cl_crtbndcl",
                        "cl_call", "cl_sndpgmmsg", "auto", "rollback", "tut_skills", "mcp_bob"))
    write_page(f, page(f, "Lab 3: Change, build, deploy, test", "3", "3", body, has_ticks=True, srcs=srcs,
                       desc="Plan a fix, change an RPG program, deploy and build it on IBM i, test it and write a change note with Bob.",
                       short="Lab 3: Change, build, deploy, test"))
