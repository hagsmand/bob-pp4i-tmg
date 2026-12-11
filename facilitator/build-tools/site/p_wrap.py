"""Pages: wrap-up and glossary."""
import lib
import prompts as P
from lib import (L, careful, check_item, checks, do, hero, kbd, linkcard, note, note_input, page, prompt, sources, table, ul,
                 write_page)
from urls import S, link


def wrap():
    f = "wrap-up.html"

    did = (
        '<ul class="linklist">'
        + linkcard(f, "lab-1-modes.html", "1", "1", "You met Bob's modes",
                   "You used Ask and IBM i Developer, a slash command and a workflow, and found why the driver paid 40 baht.", "")
        + linkcard(f, "lab-2-skills-mcp.html", "2", "2", "You taught Bob your way",
                   "You connected an MCP tool server, made a mode that cannot edit, and wrote a skill.", "")
        + linkcard(f, "lab-3-modernize.html", "3", "3", "You moved legacy code to Node.js and React",
                   "Bob planned the move, wrote tests first, moved the rules, fixed the old mistake and made a web page. You approved each step.", "")
        + "</ul>"
    )

    habits = lib_ol([
        "<strong>Read before you approve.</strong> IBM says: do not assume that AI output is correct or safe.",
        "<strong>Give Bob a clear job.</strong> Say which file, what you want back and what not to touch. Use <code>@</code> to point at a file.",
        "<strong>Use the right mode.</strong> <em>IBM i Developer</em> for IBM i work. <em>Plan</em> before a change. <em>Ask</em> when nothing may change. Make a mode with fewer tools when a job needs it.",
        "<strong>Plan, test, change.</strong> Small steps. Write the tests before the code. You approve each one.",
        "<strong>Get facts from a tool or a test.</strong> The official tariff came from an MCP tool. The test came from the same tool. Bob did not guess.",
        "<strong>Write down what works.</strong> Rules, skills and project actions live in the project folder. Your team keeps them in Git.",
    ])

    safe_rows = [
        ["Use a user profile with the fewest rights.", "Whatever the profile can do on the IBM i, Bob can do too.", "pp_security"],
        ["Keep auto-approve for <em>Edit</em> and <em>Execute</em> off.", "IBM calls both high risk. IBM says never to auto-approve in production.", "auto"],
        ["Keep the two safety settings on. IBM calls them guardrails.", "<em>Enforce qualified CL commands</em> is on by default. <em>Denied SQL statement types</em> asks you before Bob runs "
         "statements such as DROP, UPDATE or TRUNCATE.", "pp_settings"],
        ["Keep secrets out of prompts and files.", "Do not give passwords or keys to Bob. Put secret files in <code>.bobignore</code>. "
         "<code>.bobignore</code> limits Bob's file tools in your workspace. It is not a full sandbox.", "sec_gen"],
        ["Know how to trace Bob's work.", "Bob sets a special value, <code>CLIENT_APPLNAME</code>, on the SQL jobs it uses. "
         "It names the extension, so your admin can find work that came from Bob.", "pp_security"],
        ["Use your own temporary library and folder.", "Code for IBM i keeps temporary objects in a library and a folder. "
         "The default library is shared with other users.", "pp_security"],
        ["Install trusted extensions and MCP servers only.", "Bob lets you install any extension. An MCP server on your laptop has the same rights as Bob. A server on the internet receives what Bob sends to its tools. Read its code first, and send no real data to a server you do not control.", "mcp_bob"],
        ["Use rollback when Bob gets it wrong.", "IBM says rollback is better than asking Bob to fix its own bad work.", "best"],
    ]
    safe_html = table(
        ["Do this", "Why"],
        [[f"<strong>{a}</strong>", f"{b} " + '<span class="small">(' + link(k, "IBM") + ")</span>"] for a, b, k in safe_rows],
        "Eight habits for safe use", "is-plain is-top")

    data = note(
        "Where does my code go?",
        "<p>Bob is a service from IBM. You sign in with an IBMid. IBM's pages say:</p>"
        + ul("Bob runs in three regions: US East, Europe and Japan. When you pick a region, the AI processing, data processing and "
             "stored conversation data stay in that region. Some account and billing data stays in US East. "
             + link("residency", "Data residency") + ".",
             "Telemetry does not collect your code or prompts. You can turn telemetry off in the Bob settings. "
             "Enterprise users must keep it on if they want to see their data in Bobalytics, the IBM usage report. " + link("telemetry", "Telemetry data") + ".",
             "A version of Bob can run on your own systems, and the IBM i package works with it. IBM lists this for the Enterprise plan. "
             + link("pricing", "Pricing") + " and " + link("blog_3m", "Blog: three months of shipping") + ".")
        + "<p>Before you use <strong>real</strong> source code, read the answers on training and storage in the "
          + link("faq", "FAQ") + ". Ask IBM to confirm them in writing. Your company decides what may leave your network.</p>",
    )

    cheat = table(
        ["I want to…", "Do this", "More"],
        [["Work on IBM i code", "Mode <em>IBM i Developer</em>. Bob knows your connection and your library list.", link("pp_modes", "Modes")],
         ["Ask without any risk", "Mode <em>Ask</em>. It has no tool to change files.", link("modes", "Modes")],
         ["Plan before a big change", "Mode <em>Plan</em>. Ask for a plan file. Read it. Then switch to <em>IBM i Developer</em>.", link("best", "Best practices")],
         ["Give Bob your team rules", "Type <code>/init</code>. Bob writes an <code>AGENTS.md</code> file. Add your own rules. Or put files in <code>.bob/rules</code>.", link("pp_slash", "Slash commands")],
         ["Get the business rules in plain words", "<em>Start Workflow</em>, then <em>Business Rules Extraction</em>.", link("pp_workflows", "Workflows")],
         ["Review RPG code", "Type <code>/review_rpg</code> and the path of the file.", link("pp_slash", "Slash commands")],
         ["Draw the tables of a schema", "Type <code>/erd</code> and the schema name.", link("pp_slash", "Slash commands")],
         ["Give Bob a tool", "Add an MCP server in <em>Bob Settings</em>, <em>MCP</em>. Keep <em>Always allow</em> off.", link("mcp_bob", "MCP in Bob")],
         ["Make a safe role", "<em>Bob Settings</em>, <em>Modes</em>, <em>+</em>. Give it only the tools it needs.", link("custom_modes", "Custom modes")],
         ["Teach Bob a recipe", "<em>Bob Settings</em>, <em>Skills</em>, <em>+</em>. Or type <code>/create-skill</code>.", link("skills", "Skills")],
         ["Build the same way every time", "Put compile commands in <code>.vscode/actions.json</code>. Bob finds them and runs them.", link("cfi_actions", "Code for IBM i: Actions")],
         ["Copy the project to the IBM i", "The <em>Deploy</em> button. Or let a project action deploy first.", link("cfi_deploy", "Code for IBM i: Deploy")],
         ["Make fixed-format RPG free-format", "<em>Start Workflow</em>, then <em>RPG Modernization</em>. Use a copy first.", link("pp_workflows", "Workflows")],
         ["Move old code to Node.js or React", "<em>Plan</em> mode for the plan. Then <em>Agent</em> mode. Write the tests first, with the wanted values from a tool.", link("modes", "Modes")],
         ["Write tests for RPG", "The two <em>RPGUnit</em> workflows. They need RPGUnit on the IBM i.", link("pp_workflows", "Workflows")],
         ["See what depends on what", "Open the <em>Understand</em> dashboard, scan your libraries, then ask Bob.", link("pp_understand", "Understand")],
         ["Undo what Bob did", "Hover over your message and click the rollback button.", link("rollback", "Rollback")]],
        "Quick help", "is-plain is-top")

    nxt = lib_ol([
        "<strong>Pick one small job that happens often.</strong> A fee change, a new field, a report. Do it with the same steps: plan, tests, change, check. In a test library or a test folder, with your admin's OK.",
        "<strong>Write your team rules.</strong> Run <code>/init</code> and add your coding rules and naming rules. Add your compile commands to <code>.vscode/actions.json</code>.",
        "<strong>Make two skills your team needs.</strong> A change note and a test checklist are good first ones. Keep them in Git.",
        "<strong>Look at the IBM i MCP server.</strong> IBM publishes one on GitHub that gives AI tools SQL access to Db2 for i (" + link("ibmi_mcp", "IBM/ibmi-mcp-server") + "). "
        "Read its security notes first. We have not tested it for this workshop.",
        "<strong>Try Understand on one application.</strong> It scans objects and shows what calls what, so you see the effect of a change before you make it.",
        "<strong>Decide with your team.</strong> What may go to the service, who may use it, and which system. Then ask IBM for a plan that fits.",
    ])

    scope = note(
        "What Bob is for",
        "<p>IBM Bob Premium Package for i works on IBM i source code. IBM names RPG, CL, DDS, SQL and COBOL. "
        "Today the program was written in <strong>RPG</strong>. "
        "Bob is an extra helper next to the tools your team uses now. Nothing today changed those tools.</p>",
    )

    body = "".join([
        hero("R", "r", "Wrap-up",
             "You used modes, a workflow, a tool server, a skill, and you moved old code to Node.js and React. Here is what to keep, how to stay safe and what to do next.",
             [("Time", "5 minutes"), ("Bring home", "This page, your <code>docs</code> folder and your skill")]),
        "<h2>What you did</h2>", did,
        "<h2>Six habits</h2>", habits,
        "<h2>Use Bob safely at work</h2>",
        "<p>These points come from the IBM pages for Bob and for the IBM i package.</p>", safe_html,
        data,
        "<h2>Quick help</h2>", cheat,
        "<h2>Next steps</h2>",
        "<p>These steps are our advice. Do them in order, and only on a test system.</p>", nxt,
        scope,
        "<h2>Your next step</h2>",
        '<p>What is one thing you will try this month?</p>',
        note_input("next", "My next step"),
    ])
    srcs = sources(f, S("sec_gen", "pp_security", "pp_settings", "auto", "best", "rollback", "residency", "telemetry", "faq", "pp_slash",
                        "pp_workflows", "pp_understand", "blog_ann", "blog_3m", "start_project", "pp_overview", "mcp_bob", "custom_modes", "skills",
                        "cfi_actions", "cfi_deploy", "ibmi_mcp", "modes", "vite", "node_test", "mcp_transports"))
    write_page(f, page(f, "Wrap-up", "R", "r", body, srcs=srcs, desc="What you did, six habits, safe use, quick help and next steps.",
                       short="Wrap-up"))


def lib_ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


GLOSSARY = [
    ("Action (project action)", "A build command saved in <code>.vscode/actions.json</code>. Code for IBM i and Bob run it, so everybody builds the same way."),
    ("Agent mode", "A Bob mode that can write and change code. Bob still asks you first."),
    ("AGENTS.md", "A file with rules for Bob in your project. Bob reads it at the start of a task. The <code>/init</code> command makes it."),
    ("AI IDE", "A code editor with an AI helper inside. IDE means integrated development environment. Bob is one."),
    ("Approve", "Click to let Bob do what it asks, for example save a file, run a command or use a tool. Read it first."),
    ("AS/400", "An old name for the IBM i computer. Many people still use it. These pages say IBM i."),
    ("Ask mode", "A Bob mode that only reads and answers. It has no tool to change files."),
    ("Auto-approve", "A setting that lets Bob act without asking. The <em>Permissions</em> button controls it. Keep it limited."),
    ("Bob", "IBM's AI helper for developers. It lives in an editor and in a terminal."),
    ("Bobcoin", "The unit IBM uses to count and bill your Bob use."),
    ("Business rules", "The rules a program follows, such as free minutes or a maximum fee, in words that a business person can read."),
    ("Chat", "The panel where you type to Bob and read its answers."),
    ("CL", "Control language. The scripting language of the IBM i. Bob writes the test program in CL."),
    ("Code for IBM i", "A free, open source extension that connects the editor to an IBM i. Bob uses it to reach your IBM i."),
    ("Compile", "Turn source code into a program that the IBM i can run. The commands are <code>CRTBNDRPG</code> for RPG and <code>CRTBNDCL</code> for CL."),
    ("Context mention", "Typing <code>@</code> and a file name in a prompt, so Bob reads that file. Example: <code>@/rpg/parkfee.rpgle</code>."),
    ("Custom mode", "A role you make for Bob. You choose what Bob is and which tools it may use."),
    ("Deploy", "Copy your project folder from your laptop to a folder on the IBM i, so the compiler can read it."),
    ("Diff", "A view of a change: the old lines and the new lines. You read it before you approve."),
    ("IBM i Database mode", "A Bob mode from the package for SQL in Db2 for i."),
    ("IBM i Developer mode", "A Bob mode from the package. It can explain, write, compile, test and document IBM i code, and it knows your connection."),
    ("IFS", "The IBM i file system for stream files, like the folders on a PC."),
    ("Library", "A container for objects on the IBM i, such as programs and files. Your <em>current library</em> is where new objects go."),
    ("Markdown", "A simple text format for documents. Files end in <code>.md</code>."),
    ("MCP", "Model Context Protocol. A standard way to connect tools to an AI such as Bob. The tool lives in an MCP server."),
    ("MCP server", "A small program that offers tools to Bob. It can run on your laptop or on the internet. In Lab 2 it runs on the internet and tells Bob the official tariff."),
    ("Mermaid", "A text format that turns into a diagram. Bob uses it to draw."),
    ("Mode", "The role Bob plays, and the tools it may use."),
    ("Node.js", "A program that runs JavaScript outside a browser. The service and the page in Lab 3 need it. The tool server of Lab 2 is also written in it, but runs on the internet."),
    ("npm", "The tool that comes with Node.js. It installs packages and runs scripts, for example <code>npm test</code>."),
    ("React", "A way to build web pages from small parts called components. The fee page in Lab 3 uses it."),
    ("Test (unit test)", "A small check that gives a program a known input and compares the answer with the wanted answer. It says pass or fail."),
    ("Vite", "A tool that serves and builds a React page. It starts a local server on your laptop, usually on port 5173."),
    ("Object", "Anything stored in a library on the IBM i: a program, a file, a data area."),
    ("Plan mode", "A Bob mode that makes a plan first. It can write Markdown and text files, and no code."),
    ("Premium Package for i", "An add-on for Bob. It adds IBM i modes, skills, workflows and a connection to your IBM i."),
    ("Prompt", "The text you type to Bob."),
    ("PTF", "Program temporary fix. A fix for IBM i software. A PTF group is a set of fixes managed as one."),
    ("QSYS", "The part of IBM i where libraries, objects and source members live."),
    ("Rollback", "A Bob button that puts changed files back to how they were before your message."),
    ("RPG", "A programming language for IBM i. The car park program is written in it. You do not have to read it today."),
    ("Rules (project rules)", "Text files in <code>AGENTS.md</code> or <code>.bob/rules</code>. Bob follows them in every task."),
    ("Skill", "A recipe in a text file (<code>SKILL.md</code>). Bob follows it when it fits the job, or when you type its name."),
    ("Slash command", "A short command that starts with <code>/</code>, for example <code>/init</code> or <code>/review_rpg</code>."),
    ("SSH", "A safe way to connect to another computer. Code for IBM i uses it to reach your IBM i."),
    ("Tool", "One thing that Bob can do, for example read a file, run a CL command, or ask the MCP server for the tariff."),
    ("Understand", "A part of the package that scans IBM i objects and shows what depends on what."),
    ("Workflow", "A list of steps that Bob follows. Some steps use AI. Some are plain checks."),
    ("Workspace", "Where Bob looks for source. <em>Local</em> is a folder on your laptop. <em>Library List</em> and <em>IFS Working Directory</em> are on the IBM i."),
]


def glossary():
    f = "glossary.html"
    items = "".join(f"<dt>{t}</dt><dd>{d}</dd>" for t, d in sorted(GLOSSARY, key=lambda x: x[0].lower()))
    body = "".join([
        hero("A", "g", "Words list", "Short meanings for the words in these pages. Words are in A to Z order."),
        f'<dl class="glossary">{items}</dl>',
    ])
    srcs = sources(f, S("pp_modes", "pp_workspaces", "pp_workflows", "pp_skills", "pp_slash", "pp_understand", "chat", "ctx",
                        "rollback", "bobcoins", "cfi_quickstart", "cfi_deploy", "cfi_actions", "mcp_what", "custom_modes", "skills", "cl_wrkptfgrp", "cl_crtbndcl", "vite", "react_learn", "node_test"))
    write_page(f, page(f, "Words list", "A", "g", body, srcs=srcs, desc="Short meanings for the words used in the workshop pages.",
                       short="Words list"))


def build():
    wrap()
    glossary()
