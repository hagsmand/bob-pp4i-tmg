"""Lab 3: move the old RPG program to Node.js and React."""
import lib
import prompts as P
from lib import careful, code, do, hero, note, note_input, page, prompt, sources, step, steps, table, write_page
from urls import S, link


def build():
    f = "lab-3-modernize.html"
    n = len(lib.kit.TEST_CARS)

    s1 = step(
        1, "Plan the move in Plan mode", 4,
        "<p>The old program works, but nobody can change it. You want the same fee rules in <strong>Node.js</strong> (a service on your laptop) "
        "and <strong>React</strong> (a page that drivers can use). First make a plan, and read it. Bob does not write code in this step.</p>"
        "<p>Switch to <em>Plan</em> mode and start a new task. Plan mode can use MCP tools, so Bob can call <code>get_tariff</code> again. "
        "IBM says Plan mode can only write Markdown and text files.</p>" + prompt(P.L3_PLAN)
        + do("Approve the use of the tool <code>get_tariff</code>.",
             "Open <code>docs/move-plan.md</code>. Read the table of rules first. Look at the column <em>Same?</em>.",
             "Then read the list of files and the order of work.")
        + note_input("plan", "How many rules does the plan say are not the same"),
        see="<p>A plan file with three parts. The table has the rules of the program next to the official tariff. "
            "It shows <strong>two</strong> rules that are not the same: free minutes (60 or 90) and the maximum fee (200 or 250). "
            "You know this from Lab 2. Bob is not the same every time, so the table may look a little different.</p>"
            "<p>The list of files has <code>api/fee.js</code>, <code>api/server.js</code>, <code>api/test/fee.test.js</code> and a <code>web</code> folder. "
            "The order of work starts with the tests.</p>",
        stuck="<p>Bob plans to change <code>rpg/parkfee.rpgle</code>, or to use a big framework? Reply: "
              "<em>No. Do not change the RPG. Use plain Node.js with no packages, and a React page built with Vite.</em></p>"
              "<p>Plan mode is explained in " + link("modes", "Bob modes") + ".</p>",
    )

    s2 = step(
        2, "Write the tests first", 4,
        "<p>A test says what the new service must do. You write it <strong>before</strong> the code. "
        "The wanted values come from the <code>official_fee</code> tool, not from the old program, so the tests do not copy its mistakes.</p>"
        "<p>Switch to <em>Agent</em> mode. Bob can now write files. Start a new task. "
        "IBM says to use <em>IBM i Developer</em> for IBM i work, and a general mode such as <em>Plan</em> or <em>Agent</em> when a task is not about the IBM i. "
        "This task is about Node.js and React. See " + link("pp_modes", "IBM i modes") + ".</p>" + prompt(P.L3_TESTS)
        + do("Bob calls the <code>official_fee</code> tool for each car. Approve each use.",
             "Bob shows the files it wants to write: <code>api/package.json</code> and <code>api/test/fee.test.js</code>. Read the file names. Approve.",
             "Bob wants to run <code>npm test</code>. Read the command. Approve.")
        + "<p>Node.js has a test runner inside (" + link("node_test", "Node.js: Test runner") + "). You do not install anything.</p>",
        see="<p>Bob writes the two files and runs the tests. They <strong>fail</strong>, and this is right: the file <code>fee.js</code> does not exist yet. "
            "The message says <em>Cannot find module</em>. A test that fails for the right reason is a good start.</p>"
            "<p>Check the wanted values in Bob's test: 130 minutes member N wants <strong>20</strong>. 90 minutes member N wants <strong>0</strong>. "
            "700 minutes member S wants <strong>198</strong>.</p>",
        stuck="<p>Bob also writes <code>fee.js</code>? Say: <em>Stop. Delete api/fee.js. I want the tests first.</em> Or use the <em>rollback</em> button. "
              "See " + link("rollback", "Rollback") + ".</p>"
              "<p><strong><em>command not found: npm</em>?</strong> Node.js is not on this laptop. Go back to the setup check.</p>",
    )

    s3 = step(
        3, "Let Bob move the rules", 5,
        "<p>Now Bob reads the old program and writes the same rules in Node.js. You tell Bob to <strong>copy the program exactly</strong>, "
        "even where it differs from the tariff. A move should not change what a program does. Fix things <em>after</em> the move, with tests as your safety net.</p>"
        + prompt(P.L3_MOVE)
        + do("Bob reads <code>rpg/parkfee.rpgle</code>. You do not need to read it.",
             "Bob shows the new file <code>api/fee.js</code> as a diff. Read it like a manager: are there comments? Are the names clear? "
             "Do you see the numbers <strong>60</strong> and <strong>200</strong>?",
             "Approve the file. Approve <code>npm test</code>.")
        + note_input("red", "Number of tests that fail"),
        see="<p>Bob writes <code>api/fee.js</code> and runs the tests. <strong>5 tests fail and 2 pass.</strong> "
            "The test for the driver's car says: wanted <strong>20</strong>, got <strong>40</strong>.</p>"
            "<p>Bob moved the rules faithfully, with the old mistake inside. Now you have <strong>proof</strong>, in a test, of what Lab 1 and Lab 2 found by reading. "
            "Nobody read one line of RPG.</p>",
        stuck="<p>Bob already uses 90 and 250? That is also a good result: Bob may have used the comments at the top of the program, or the tool. "
              "Then all " + str(n) + " tests pass. Ask: <em>Which numbers did you use, and where do they come from?</em> Then go on to step 4.</p>"
              "<p>Bob wants to add a package like <em>jest</em>? Say no. The rules say: no package that I did not ask for.</p>",
    )

    s4 = step(
        4, "Fix it, and see the tests turn green", 3,
        "<p>Now fix the new code. The tests tell you when you are done.</p>" + prompt(P.L3_FIX)
        + do("Bob calls <code>get_tariff</code>. Approve.",
             "Read the diff. Is it <strong>two numbers</strong>? Free minutes <strong>90</strong>, maximum fee <strong>250</strong>? "
             "Bob may also change the comment above them. That is fine. Any other change is not.",
             "Approve the diff. Approve <code>npm test</code>.")
        + note_input("green", "Number of tests that pass"),
        see="<p><strong>" + str(n) + " tests pass.</strong> The driver in the story now pays <strong>20</strong> baht in the new service.</p>"
            "<p>The old RPG program is not changed. It still says 40. You can talk to the manager about when to switch.</p>",
        stuck="<p>Still red? Do not go on. Copy the failing test to Bob and say: <em>Why does this car fail? Use the official_fee tool.</em></p>"
              "<p>Bob changes more than two numbers? Do not approve. Say: <em>Too much. Change only the numbers that differ from the tariff.</em></p>",
    )

    s5 = step(
        5, "Make it a web service", 3,
        "<p>The rules are now a function. A page cannot call a function in another program, so Bob wraps it in a small web service.</p>"
        + prompt(P.L3_SERVICE)
        + do("Read the diff. Look for <code>/api/fee</code> and the number <code>3001</code>.",
             "Approve the file and the change of <code>package.json</code>.")
        + "<p>Now start the service yourself, so you see what Bob built. Open a terminal, as in the setup check, and go to the practice folder. Then type:</p>"
        + code("cd api\nnpm start", copy=True)
        + "<p>Leave this terminal open. Open a <strong>second</strong> terminal in the practice folder, and ask the service for the driver's car:</p>"
        + code('curl "http://localhost:3001/api/fee?minutes=130&receipt=0&member=N"', copy=True),
        see="<p>The first terminal says <em>Fee service is running on http://localhost:3001</em>. The second shows <code>{\"fee\":20,\"returnCode\":\"0\"}</code>.</p>",
        stuck="<p><strong>Windows PowerShell?</strong> <code>curl</code> may work differently. Open the address in your browser instead: "
              "<code>http://localhost:3001/api/fee?minutes=130&amp;receipt=0&amp;member=N</code>.</p>"
              "<p><strong>Port 3001 in use?</strong> Ask your facilitator. Another program uses it.</p>",
    )

    s6 = step(
        6, "Make the React page", 5,
        "<p>React builds a web page from <em>components</em>. A component is a piece of the page that has its own logic and look. "
        "See " + link("react_learn", "React: Quick Start") + ". Bob writes the page. You look at the result.</p>"
        + prompt(P.L3_WEB)
        + do("Bob shows the files one by one. Approve each. Look at <code>web/package.json</code>: only four packages?",
             "Read <code>web/vite.config.js</code>. It says that <code>/api</code> goes to port 3001. This is why the page can talk to your service.",
             "Now let Bob install the packages. Copy this prompt. Bob asks before it runs the command. Read the command first.")
        + prompt(P.L3_INSTALL),
        see="<p>Seven new files in the folder <code>web</code>. After the install, a folder <code>node_modules</code> appears (it is big, and that is normal).</p>",
        stuck="<p><strong>Bob runs <em>npm create vite</em> and it asks questions?</strong> Press <em>Ctrl+C</em>, click <em>Reject</em> and say: "
              "<em>Do not use npm create. Write the files yourself.</em></p>"
              "<p><strong>The install is slow or fails?</strong> It needs the internet and the npm registry. Tell your facilitator. "
              "The facilitator has a copy of the files.</p>"
              "<p>Vite has its own pages: " + link("vite", "Vite: Getting started") + ".</p>",
    )

    s7 = step(
        7, "Run it and try it", 3,
        "<p>Keep the service from step 5 running. Open a <strong>third</strong> terminal in the practice folder, and start the page:</p>"
        + code("cd web\nnpm run dev", copy=True)
        + do("Open <code>http://localhost:5173</code> in your browser.",
             "Click <em>Show my fee</em> with the first values (130 minutes, receipt 0, No card).",
             "Try these cars from the tests: 700 minutes with <em>Silver</em>, and 250 minutes with receipt 800 and <em>Gold</em>.",
             "Type a minus number or leave the minutes empty. See the message.")
        + note_input("fee", "Fee for 130 minutes, no card"),
        see="<p>A small card with the title <em>Demo Mall car park</em> and a form. <strong>20 baht</strong> for the first car, "
            "<strong>198 baht</strong> for 700 minutes Silver, and <strong>Free</strong> for the Gold car.</p>"
            "<p>You moved a 2003 RPG program to a web page. You approved each step, and you proved it with tests.</p>",
        stuck="<p><strong>The page says <em>The fee service does not answer</em>?</strong> The service from step 5 is not running. Start it in its own terminal.</p>"
              "<p><strong>Port 5173 is busy?</strong> Vite says so, and uses the next port. Use the address that it shows.</p>"
              "<p>Vite needs Node.js 20.19 or newer, or 22.12 or newer. Check with <code>node --version</code>. See " + link("vite", "Vite: Getting started") + ".</p>",
    )

    s8 = step(
        8, "Write the change note with your skill", 2,
        "<p>In Lab 2 you taught Bob a skill. Now use it. Copy this prompt.</p>" + prompt(P.L3_NOTE)
        + "<p>Bob uses your recipe. It writes the note in the format you set. It does not touch any code.</p>",
        see="<p>A new file <code>docs/CHANGES.md</code> with one note: a title, the date, the reason, what changed in business words, where the files are, "
            "and <strong>" + str(n) + " cars, " + str(n) + " as expected</strong>. The note is under 12 lines.</p>"
            "<p>Check that the note says the RPG program is <strong>not</strong> changed.</p>",
        stuck="<p>Bob does not know <code>/change-note</code>? Check that the skill from Lab 2 is on, in <em>Bob Settings</em>, <em>Skills</em>. "
              "Or tell Bob: <em>Use the change-note skill.</em></p>",
        skip=True,
    )

    s9 = step(
        9, "Check what Bob did", 1,
        "<p>Last check. Look at the list of changed files in the chat. Then ask Bob.</p>"
        + prompt("List every file you created or changed in this task. Say for each if it is code, a test or a document. "
                 "Did you change anything in the folder rpg? Do not change anything."),
        see="<p>New: <code>docs/move-plan.md</code>, <code>api/package.json</code>, <code>api/fee.js</code>, <code>api/server.js</code>, <code>api/test/fee.test.js</code>, "
            "the files in <code>web</code> and <code>docs/CHANGES.md</code>. <strong>Nothing</strong> in the folder <code>rpg</code>.</p>",
        skip=True,
    )

    learn = note(
        "What you learned",
        "<ul>"
        "<li><strong>Plan first.</strong> Plan mode gave you a table and an order of work. You read it before any code existed.</li>"
        "<li><strong>Tests first.</strong> The wanted values came from a tool, so the tests were the law, not the old program.</li>"
        "<li><strong>Move, then fix.</strong> Bob copied the old rules, the tests showed the old mistake, and a small diff fixed it.</li>"
        "<li><strong>Bob can write more than RPG.</strong> The same assistant made a Node.js service and a React page, with the same rules and the same approvals.</li>"
        "<li>You read <strong>plans, diffs and test results</strong>. You did not read RPG.</li>"
        "</ul>",
    )

    scope = careful(
        "Before you start",
        "<p>This lab runs everything on your <strong>laptop</strong>. Nothing is built on the IBM i, and the RPG program is not changed. "
        "Bob can run commands now, so read each command before you approve it. IBM says that Edit and Execute are high risk and should never be auto-approved in production. "
        + link("auto", "Auto-approve") + ".</p>"
        "<p>Do not let Bob install packages that you did not ask for. A package is code from the internet.</p>",
    )

    extra = (
        "<h2>If you finish early</h2>"
        '<div class="extra"><span class="callout-title">Write a short guide</span>'
        "<p>Ask Bob for a guide to start the service and the page.</p>" + prompt(P.L3_EXTRA_README) + "</div>"
        '<div class="extra"><span class="callout-title">Build the old program on the IBM i</span>'
        "<p>Bob can also compile the RPG program on your IBM i. This uses the project actions in <code>.vscode/actions.json</code>. "
        "The <em>Deploy</em> button copies your folder to the IBM i first. Do this only if your facilitator says so, and only into the library that your facilitator gives you.</p>"
        + prompt(P.L3_EXTRA_BUILD)
        + "<p>See " + link("cfi_actions", "Code for IBM i: Actions") + " and " + link("cfi_deploy", "Code for IBM i: Deploy") + ".</p></div>"
    )

    body = "".join([
        hero("3", "3", "Lab 3: From RPG to Node.js and React",
             "Bob moves the fee rules of the old program to a Node.js service and a React page. It plans first, writes the tests first, and you approve each step.",
             [("Time", "30 minutes"), ("Modes", "Plan, Agent"), ("Bob features", "Plan mode, MCP tool, tests, skill"),
              ("You do", "Read plans, diffs and test results"), ("Needs", "Node.js 22.12 or newer, internet for npm")]),
        scope,
        steps([s1, s2, s3, s4, s5, s6, s7, s8, s9]),
        learn,
        extra,
    ])
    srcs = sources(f, S("modes", "pp_modes", "mcp_bob", "custom_modes", "skills", "auto", "rollback", "pp_tools", "node_test", "vite", "react_learn",
                        "nodejs", "cfi_actions", "cfi_deploy"))
    write_page(f, page(f, "Lab 3: From RPG to Node.js and React", "3", "3", body, has_ticks=True, srcs=srcs,
                       desc="Plan, test and move a legacy RPG program to a Node.js service and a React page with Bob.",
                       short="Lab 3: From RPG to Node.js and React"))
