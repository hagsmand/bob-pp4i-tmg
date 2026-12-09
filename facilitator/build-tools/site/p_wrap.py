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
        + linkcard(f, "scenario-1-document.html", "1", "1", "You made documents",
                   "Bob wrote a design document and a business rules report from RPG source.", "")
        + linkcard(f, "scenario-2-explain.html", "2", "2", "You asked Bob why",
                   "Bob explained the code, followed one car, and you found two comments that are wrong.", "")
        + linkcard(f, "scenario-3-javascript.html", "3", "3", "You built it in JavaScript",
                   "Bob wrote the same rules. " + str(lib.NCASES) + " tests said they match the RPG.", "")
        + "</ul>"
    )

    habits = lib_ol([
        "<strong>Read before you approve.</strong> IBM says: do not assume that AI output is correct or safe.",
        "<strong>Give Bob a clear job.</strong> Say which file, what you want back and what not to touch. Use <code>@</code> to point at a file.",
        "<strong>Use the right mode.</strong> IBM says to use <em>IBM i Developer</em> for IBM i code. Use <em>Plan</em> before big work.",
        "<strong>Start a new chat for a new job.</strong> Old talk can confuse Bob.",
        "<strong>Check with a test or a second person.</strong> The tests in Scenario 3 are the reason you can trust that code.",
        "<strong>The code shows what runs. The business decides what is right.</strong> Bob can tell you the first. It cannot tell you the second.",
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
        ["Install trusted extensions only.", "Bob lets you install any extension. Add only the ones you trust.", "pp_security"],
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
        [["Understand a program", "Mode <em>IBM i Developer</em>. Type <code>@/path/file</code> and ask. Say what you want back.", link("pp_modes", "Modes")],
         ["Make a design document", "Ask for a design document with Mermaid diagrams. Say where to save it.", link("blog_ann", "IBM launch post")],
         ["Get the business rules in plain words", "<em>Start Workflow</em>, then <em>Business Rules Extraction</em>.", link("pp_workflows", "Workflows")],
         ["Review RPG code", "Type <code>/review_rpg</code> and the path of the file.", link("pp_slash", "Slash commands")],
         ["Draw the tables of a schema", "Type <code>/erd</code> and the schema name.", link("pp_slash", "Slash commands")],
         ["Give Bob your team rules", "Type <code>/init</code>. Bob writes an <code>AGENTS.md</code> file. Add your own rules to it.", link("start_project", "Tutorial")],
         ["Plan before a big change", "Mode <em>Plan</em>. Ask for a plan file. Read it. Then switch to Agent mode.", link("best", "Best practices")],
         ["Make fixed-format RPG free-format", "<em>Start Workflow</em>, then <em>RPG Modernization</em>. Use a copy first.", link("pp_workflows", "Workflows")],
         ["Write tests for RPG", "The two <em>RPGUnit</em> workflows. They need RPGUnit on the IBM i. This part is optional.", link("pp_workflows", "Workflows")],
         ["See what depends on what", "Open the <em>Understand</em> dashboard, scan your libraries, then ask Bob.", link("pp_understand", "Understand")],
         ["Undo what Bob did", "Hover over your message and click the rollback button.", link("rollback", "Rollback")]],
        "Quick help", "is-plain is-top")

    nxt = lib_ol([
        "<strong>Pick one program that nobody on the team fully understands.</strong> IBM's launch post gives the same advice. "
        "Repeat Scenario 1 and 2 on it, in a test library, with your admin's OK.",
        "<strong>Write your team rules.</strong> Run <code>/init</code> and add your coding rules and naming rules to <code>AGENTS.md</code>. "
        "Bob then follows them in every chat.",
        "<strong>Try Understand on one application.</strong> It scans objects and shows what calls what, so you can see the effect of a change before you make it.",
        "<strong>Try RPG Modernization on a copy of one program.</strong> Compile the result on your own system and test it.",
        "<strong>Decide with your team.</strong> What may go to the service, who may use it, and which system. Then ask IBM for a plan that fits.",
    ])

    scope = note(
        "What Bob is for",
        "<p>IBM Bob Premium Package for i works on IBM i source code. IBM names RPG, CL, DDS, SQL and COBOL. "
        "You used it on <strong>RPG source code</strong> today. "
        "Bob is an extra helper next to the tools your team uses now. Nothing today changed those tools.</p>",
    )

    body = "".join([
        hero("R", "r", "Wrap-up",
             "You made documents, asked questions and built JavaScript. Here is what to keep, how to stay safe and what to do next.",
             [("Time", "5 minutes"), ("Bring home", "This page and your <code>docs</code> folder")]),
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
                        "pp_workflows", "pp_understand", "blog_ann", "blog_3m", "start_project", "pp_overview"))
    write_page(f, page(f, "Wrap-up", "R", "r", body, srcs=srcs, desc="What you did, six habits, safe use, quick help and next steps.",
                       short="Wrap-up"))


def lib_ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


GLOSSARY = [
    ("Agent mode", "A Bob mode that can write and change code. Bob still asks you first."),
    ("AGENTS.md", "A file with rules for Bob in your project. Bob reads it at the start of a chat. The <code>/init</code> command makes it."),
    ("AI IDE", "A code editor with an AI helper inside. IDE means integrated development environment. Bob is one."),
    ("Approve", "Click to let Bob do what it asks, for example save a file or run a command. Read it first."),
    ("AS/400", "An old name for the IBM i computer. Many people still use it. These pages say IBM i."),
    ("Ask mode", "A Bob mode that only reads and answers. It cannot change files."),
    ("Auto-approve", "A setting that lets Bob act without asking. The <em>Permissions</em> button controls it. Keep it limited."),
    ("Bob", "IBM's AI helper for developers. It lives in an editor and in a terminal."),
    ("Bobcoin", "The unit IBM uses to count and bill your Bob use."),
    ("Business rules", "The rules a program follows, such as free minutes or a maximum fee, in words that a business person can read."),
    ("Chat", "The panel where you type to Bob and read its answers."),
    ("Code for IBM i", "A free, open source extension that connects the editor to an IBM i. Bob uses it to reach your IBM i."),
    ("Context mention", "Typing <code>@</code> and a file name in a prompt, so Bob reads that file. Example: <code>@/rpg/parkfee.rpgle</code>."),
    ("Factor 1 and Factor 2", "The first value and the second value of an RPG calculation line. Columns 12–25 and 36–49."),
    ("Fixed-format RPG", "The older way of writing RPG. Each part of a line must sit in set columns."),
    ("Free-format RPG", "The newer way. Lines look like code in other languages. No set columns."),
    ("IBM i Developer mode", "A Bob mode from the package. It can explain, write, compile, test and document IBM i code."),
    ("IBM i Database mode", "A Bob mode from the package for SQL in Db2 for i."),
    ("IFS", "The IBM i file system for stream files, like the folders on a PC."),
    ("Indicator", "An RPG switch with a number, ON or OFF. One line sets it. A later line looks at it."),
    ("JavaScript", "A programming language. It runs in browsers and, with Node.js, on your laptop or a server."),
    ("Markdown", "A simple text format for documents. Files end in <code>.md</code>."),
    ("Mermaid", "A text format that turns into a diagram. Bob uses it to draw."),
    ("Mode", "The role Bob plays. Each mode has its own tools and rules."),
    ("Node.js", "A program that runs JavaScript outside a browser."),
    ("Parameter", "A value you give to a program when you call it. PARKFEE has five."),
    ("Plan mode", "A Bob mode that makes a plan first. It can write Markdown and text files, and no code."),
    ("Premium Package for i", "An add-on for Bob. It adds IBM i modes, skills, workflows and a connection to your IBM i."),
    ("Prompt", "The text you type to Bob."),
    ("PTF", "Program temporary fix. A fix for IBM i software. A PTF group is a set of fixes managed as one."),
    ("QSYS", "The part of IBM i where libraries, objects and source members live."),
    ("Return code", "A value a program gives back to say how it went. PARKFEE gives 0 for OK and E for bad input."),
    ("Rollback", "A Bob button that puts changed files back to how they were before your message."),
    ("RPG", "A programming language for IBM i. This workshop uses RPG IV in the fixed format."),
    ("Skill", "A set of ready-made instructions for Bob. Bob loads the right skill when it is useful."),
    ("Slash command", "A short command that starts with <code>/</code>, for example <code>/init</code> or <code>/review_rpg</code>."),
    ("Source member", "One piece of source code stored in a source file on IBM i."),
    ("SSH", "A safe way to connect to another computer. Code for IBM i uses it to reach your IBM i."),
    ("Subroutine", "A named block of RPG lines. It starts with BEGSR and ends with ENDSR. EXSR runs it."),
    ("Test", "A small check that runs a program and compares the answer with the right one."),
    ("Understand", "A part of the package that scans IBM i objects and shows what depends on what."),
    ("Workflow", "A list of steps that Bob follows. Some steps use AI. Some are plain checks."),
    ("Workspace", "Where Bob looks for source. <em>Local</em> is a folder on your laptop. <em>Library List</em> and <em>IFS Working Directory</em> are on the IBM i."),
]


def glossary():
    f = "glossary.html"
    items = "".join(f"<dt>{t}</dt><dd>{d}</dd>" for t, d in GLOSSARY)
    body = "".join([
        hero("A", "g", "Words list", "Short meanings for the words in these pages. Words are in A to Z order."),
        f'<dl class="glossary">{items}</dl>',
    ])
    srcs = sources(f, S("pp_modes", "pp_workspaces", "pp_workflows", "pp_skills", "pp_slash", "pp_understand", "chat", "ctx",
                        "rollback", "bobcoins", "cfi_quickstart", "node_cli", "cl_wrkptfgrp", "rpg_calc"))
    write_page(f, page(f, "Words list", "A", "g", body, srcs=srcs, desc="Short meanings for the words used in the workshop pages.",
                       short="Words list"))


def build():
    wrap()
    glossary()
