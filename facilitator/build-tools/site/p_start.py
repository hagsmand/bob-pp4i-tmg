"""Pages: index (start here), before (prep), setup (setup check)."""
import lib
import prompts as P
from lib import (L, board, careful, check_item, checks, code, do, hero, kbd, linkcard, note, page, prompt, sources,
                 step, steps, table, ul, write_page)
from urls import S, link


def index():
    f = "index.html"
    story_jobs = (
        '<ol>'
        f'<li><a href="{lib.rel(f, "lab-1-modes.html")}"><strong>Find out</strong> why the driver paid 40 baht. Bob reads the program for you.</a></li>'
        f'<li><a href="{lib.rel(f, "lab-2-skills-mcp.html")}"><strong>Teach Bob</strong> your way of working: a tool, a role and a recipe.</a></li>'
        f'<li><a href="{lib.rel(f, "lab-3-modernize.html")}"><strong>Move the program</strong> to Node.js and React, and test it.</a></li>'
        '</ol>'
    )
    ideas = (
        '<dl class="kv">'
        '<dt>Bob</dt><dd>An AI helper inside a code editor. You type what you want. Bob answers, writes files and runs commands.</dd>'
        '<dt>Mode</dt><dd>The role Bob plays, and the tools it may use. <em>Ask</em> only reads. <em>Plan</em> makes plans. '
        '<em>Agent</em> writes code. <em>IBM i Developer</em> knows your IBM i and can build on it. You can make your own mode.</dd>'
        '<dt>Skill</dt><dd>A recipe in a text file. Bob follows it when it fits the job.</dd>'
        '<dt>MCP</dt><dd>A standard way to plug a tool into Bob. The tool can be a small program, a database or a service.</dd>'
        '<dt>Approve</dt><dd>Bob asks before it saves a file or runs a command. You read first. Then you click.</dd>'
        '</dl>'
    )
    rules = careful(
        "Five rules for today",
        '<ol>'
        '<li><strong>Read before you approve.</strong> Bob can be wrong. IBM says: do not assume AI output is correct or safe.</li>'
        '<li><strong>Never type a password or a secret key</strong> in a prompt or in a settings file.</li>'
        '<li><strong>Work only in the practice folder.</strong> Do not touch real company code or libraries today.</li>'
        '<li><strong>Keep Edit and Execute on manual approval.</strong> Auto-approve skips your check.</li>'
        '<li><strong>Ask for help early.</strong> Stuck for 3 minutes? Ask.</li>'
        '</ol>',
    )
    pages = (
        '<ul class="linklist">'
        + linkcard(f, "before.html", "B", "g", "Before the workshop", "A checklist for you, your IBM i admin and your network team.", "prep")
        + linkcard(f, "setup.html", "G", "g", "Setup check", "Open the files. Connect to IBM i. Say hello to Bob.", "10 min")
        + linkcard(f, "lab-1-modes.html", "1", "1", "Lab 1: Meet Bob's modes", "Ask mode, IBM i Developer mode, a slash command and a workflow.", "30 min")
        + linkcard(f, "lab-2-skills-mcp.html", "2", "2", "Lab 2: Teach Bob your way", "Connect an MCP server. Make a custom mode and a skill.", "25 min")
        + linkcard(f, "lab-3-modernize.html", "3", "3", "Lab 3: From RPG to Node.js and React", "Plan, write tests, move the rules to Node.js, make a React page.", "30 min")
        + linkcard(f, "wrap-up.html", "R", "r", "Wrap-up", "Safe use, a cheat sheet and next steps.", "5 min")
        + linkcard(f, "glossary.html", "A", "g", "Words list", "Short meanings of the words in these pages.", "")
        + "</ul>"
    )
    body = "".join([
        hero("G", "g", "Bob for IBM i: a hands-on workshop",
             "In two hours you will use IBM Bob's modes, skills and tools to find a fault, then move the old program to Node.js and React and test it. "
             "You do not need to know RPG. You do not need to write code.",
             [("Time", "2 hours"), ("Level", "No RPG, no AI editor skills needed"), ("Program", "PARKFEE, a car park fee program"),
              ("You need", "A laptop with Bob and the internet. Node.js for Lab 3. A link to a test IBM i")]),
        '<h2 id="story">The story</h2>',
        "<p>Welcome to the car park office at Demo Mall.</p>",
        "<p>A program called <strong>PARKFEE</strong> works out the fee for every car. It was written in 2003. "
        "The people who wrote it have left. Nobody on the team reads RPG, and nobody has a document that says what it does.</p>",
        "<p>Last week a driver complained. She parked for 130 minutes and paid 40 baht. "
        "The sign at the gate says the first 90 minutes are free. She says she should pay 20 baht.</p>",
        "<p>You are the new developer. Your manager gives you three jobs:</p>",
        story_jobs,
        "<p>Bob does the reading and the typing. You stay in charge. You approve each step and you check each result.</p>",
        '<p class="small">The mall, the program and the driver are made up for this workshop.</p>',
        note("What Bob is for",
             "<p>IBM i is the current name of the system that many people still call the AS/400. "
             "IBM Bob Premium Package for i helps with IBM i source code. IBM lists RPG, CL, DDS, SQL and COBOL. "
             "Today the program is written in <strong>RPG</strong>. Bob is an extra helper. It does not replace the tools "
             "your team uses now, and nothing in this workshop changes them.</p>"),
        "<h2>Plan for the two hours</h2>",
        '<p>Select a line to jump to that part.</p>',
        board(f),
        "<h2>Five ideas to know</h2>",
        ideas,
        "<h2>Rules for today</h2>",
        rules,
        "<h2>All pages</h2>",
        pages,
    ])
    srcs = sources(f, S("pp_overview", "pp_modes", "modes", "skills", "mcp_what", "sec_gen", "auto"))
    write_page(f, page(f, "Start here", "G", "g", body,
                       desc="A two hour hands-on workshop for IBM Bob Premium Package for i: modes, skills, MCP and moving legacy code to Node.js and React.",
                       srcs=srcs, short="Start here"))


def before():
    f = "before.html"
    you = checks([
        ("b1", "<strong>IBMid.</strong> Make sure you have one. Bob signs you in with it. "
               + link("signin", "How sign-in works") + "."),
        ("b2", "<strong>Bob plan with the Premium Package for i.</strong> Your company admin or your IBM partner gives you access. "
               "A trial base plan cannot use add-ons. See the cost note below."),
        ("b3", "<strong>Laptop.</strong> Mac with Apple silicon (M1 or newer) or Windows with an x64 processor. "
               "Bob needs 4 GB of memory (8 GB is better) and 500 MB of free disk."),
        ("b4", "<strong>Install Bob.</strong> Go to " + link("dl_bob", "bob.ibm.com/download") + ". On a Mac, pick the ARM installer. "
               "Run the installer. It takes about 5 minutes. " + link("install", "Installing IBM Bob") + "."),
        ("b5", "<strong>Sign in</strong> with your IBMid when Bob asks. Bob opens your browser. Come back to Bob when you are done."),
        ("b6", "<strong>Install the package.</strong> Bob checks your plan when it starts. If Bob shows a message about the "
               "Premium Package for i, click <em>Install</em>. " + link("pkg_index", "How it works") + "."),
        ("b7", "<strong>Check the extensions.</strong> Open <em>Extensions</em> in Bob. Look for: Code for IBM i, Db2 for IBM i, "
               "RPGLE, CLLE, IBM i Testing and IBMi Languages. The package installs them for you."),
        ("b8", "<strong>Install Node.js (for Lab 3 only).</strong> The new web service and page in Lab 3 run on it. Labs 1 and 2 do not need it. Get an LTS version (long-term support) from " + link("nodejs", "nodejs.org") + ". "
               "When this page was made, the LTS versions were 22, 24 and 26. Then open a terminal and type "
               "<code>node --version</code>. You should see <code>v22.12</code> or a higher number."),
        ("b9", "<strong>Connect to the test IBM i.</strong> Your admin gives you the host name, your user name and a password or key. "
               "See " + link("cfi_quickstart", "Code for IBM i: Quick start") + "."),
        ("b10", "<strong>Use a current Bob version.</strong> The package needs Bob IDE 2.0.0 or higher. "
                "IBM ends support for Bob IDE 2.0.2 and 2.1.0 on 6 January 2027, so install the newest version."),
    ])
    admin = checks([
        ("a1", "<strong>Use a test system.</strong> Not production. No real customer data."),
        ("a2", "<strong>IBM i 7.4 or newer.</strong> The package needs IBM i 7.4 or higher."),
        ("a3", "<strong>Db2 PTF group.</strong> On IBM i 7.4, group <code>SF99704</code> must be at level 13 or higher. "
               "Run <code>WRKPTFGRP PTFGRP(*ALL) PTFGRPLVL(*INSTALLED)</code>. IBM says this shows the latest installed level of each group. "
               "Find SF99704 in the list. See " + link("cl_wrkptfgrp", "WRKPTFGRP") + "."),
        ("a4", "<strong>SSH.</strong> Licensed program 5733-SC1 gives SSH support. Start the daemon with "
               "<code>STRTCPSVR SERVER(*SSHD)</code>. See " + link("cl_strtcpsvr", "STRTCPSVR") + "."),
        ("a5", "<strong>User QSSHD</strong> must be enabled. If your <code>sshd_config</code> uses AllowUsers, DenyUsers, AllowGroups or "
               "DenyGroups, each workshop user must be allowed."),
        ("a6", "<strong>One user profile per person, with the fewest rights.</strong> Bob can do anything the profile can do. "
               "IBM says to use least privilege. The labs read and explain code on the IBM i. They do not need the right to create objects."),
        ("a9", "<strong>Optional: one empty library per person.</strong> Only if you want to show the IBM i build at the end of Lab 3. Then each person needs a library such as <code>WS01</code>, the right to create objects in it, and the ILE RPG compiler on the system."),
        ("a7", "<strong>Own temporary library per person.</strong> Code for IBM i keeps temporary objects in a library. The default is ILEDITOR, "
               "shared with other users. IBM says a personal library, closed to other users, is safer."),
        ("a8", "<strong>Do one dry run.</strong> Connect one laptop, open the practice files and ask Bob one question. "
               "The " + link("pp_prereq", "IBM prerequisites page") + " lists what must be in place."),
    ])
    net = checks([
        ("n1", "<strong>Allow these addresses on HTTPS (port 443).</strong> IBM lists them on " + link("firewall", "this page") + ". "
               "Every region needs: <code>bob.ibm.com</code>, <code>api.us-east.bob.ibm.com</code>, <code>iam.cloud.ibm.com</code>, "
               "<code>console-ibm-prod.verify.ibm.com</code>, <code>idaas-eu02a.verify.ibm.com</code>, <code>idaas-eu02b.verify.ibm.com</code>, "
               "<code>idaas.ice.ibmcloud.com</code>, <code>idaas-eu01b.ice.ibmcloud.com</code>, <code>www.ibm.com</code>, "
               "<code>login.ibm.com</code> and <code>myibm.ibm.com</code>."),
        ("n2", "<strong>Add the address for your region.</strong> Bob runs in US East, Europe and Japan. The page above lists the extra "
               "addresses for Europe and Japan."),
        ("n3", "<strong>Allow SSH</strong> from the laptops to the test IBM i. Ask your IBM i admin which port SSH uses."),
        ("n4", "<strong>Use a proxy?</strong> Read " + link("proxy", "Configuring proxy settings") + "."),
    ])
    cost = note(
        "About cost",
        "<p>The package is an add-on to a paid Bob plan. IBM shows a price of $40 a month for the IBM i package, on top of the base plan. "
        "IBM says prices are only a guide and change by country. Bob uses <em>Bobcoins</em> for work, so heavy use costs more. "
        "IBM's product page also lists a first month free for new subscribers, until 31 December 2026 (" + link("ibm_product", "IBM page") + "). "
        "Ask your IBM contact for a team plan. " + link("pricing", "Bob pricing") + " and " + link("bobcoins", "Bobcoins") + ".</p>",
    )
    body = "".join([
        hero("B", "g", "Before the workshop",
             "Do these things two days before. Most of the time is waiting for installs. Tick each box when it is done.",
             [("Your part", "About 45 minutes"), ("Admin and network", "Once for the whole group")]),
        "<h2>You do this</h2>", you,
        "<h2>Your IBM i admin does this</h2>",
        "<p>One time, for the test system.</p>", admin,
        "<h2>Your network team does this</h2>", net,
        cost,
        '<p><a href="' + lib.rel(f, "setup.html") + '">All done? Go to the setup check.</a></p>',
    ])
    srcs = sources(f, S("pp_prereq", "pkg_index", "install", "firewall", "proxy", "signin", "pp_security", "cl_wrkptfgrp",
                        "cl_strtcpsvr", "cfi_quickstart", "pricing", "bobcoins", "welcome", "node_releases", "ibm_product", "changelog"))
    write_page(f, page(f, "Before the workshop", "B", "g", body, has_ticks=True, srcs=srcs,
                       desc="A checklist to finish before the workshop.", short="Before the workshop"))


def setup():
    f = "setup.html"
    S1 = step(
        1, "Get the practice files", 2,
        "<p>Download <a href=\"files/workshop-files.zip\">workshop-files.zip</a>, or copy it from your facilitator. Unzip it.</p>",
        see="<p>A folder named <code>workshop-files</code>. It holds the folders <code>rpg</code>, <code>api</code>, <code>web</code>, <code>docs</code>, <code>.vscode</code> and <code>.bob</code>, "
            "and the files <code>AGENTS.md</code> and <code>README.txt</code>. Some folders start with a dot. Your file manager may hide them. That is fine.</p>",
        stuck="<p>No zip tool? Ask your facilitator for the folder on a USB stick.</p>",
    )
    S2 = step(
        2, "Open the folder in Bob", 1,
        "<p>In Bob, choose <em>File</em>, then <em>Open Folder</em>. Pick <code>workshop-files</code>.</p>"
        "<p>If Bob asks <em>Do you trust the authors of the files in the folder?</em>, click <em>Yes, I trust the authors</em>.</p>",
        see="<p>The Explorer on the left shows <code>rpg</code>, <code>api</code>, <code>web</code> and <code>docs</code>.</p>",
    )
    S3 = step(
        3, "Connect to your IBM i", 2,
        "<p>You made the first connection in <em>Before the workshop</em>. Now open the <em>IBM i: Servers</em> view. "
        "Click the name of your test system. Type your password if Bob asks.</p>",
        see="<p>The status bar shows the name of the IBM i system you are connected to.</p>",
        stuck="<p>The connection fails? Open the <em>Output</em> panel and pick <em>Code for IBM i</em>. It shows the messages from the IBM i. "
              "Then ask your admin: is the SSH daemon running, and is your user allowed? "
              + link("pp_trouble", "Troubleshooting page") + ".</p>",
    )
    S4 = step(
        4, "Open the Bob chat", 1,
        "<p>Click the Bob icon next to the navigation bar. Or press " + kbd("Option") + " + " + kbd("Command") + " + " + kbd("B")
        + " on a Mac, or " + kbd("Ctrl") + " + " + kbd("Alt") + " + " + kbd("B") + " on Windows.</p>",
        see="<p>A chat panel with a box to type in.</p>",
    )
    S5 = step(
        5, "Choose the IBM i Developer mode", 1,
        "<p>Click the mode list on the left of the chat box. Choose <em>IBM i Developer</em>.</p>",
        see="<p>The mode list now says <em>IBM i Developer</em>.</p>",
        stuck="<p>You do not see <em>IBM i Developer</em>? The package may not be installed. "
              "Go back to <a href=\"" + lib.rel(f, "before.html") + "\">Before the workshop</a>.</p>",
    )
    S6 = step(
        6, "Check your permissions", 1,
        "<p>Click <em>Permissions</em>, next to the mode list. Turn on <em>Read</em> only. Leave all other boxes off.</p>"
        "<p>With this setting Bob reads files alone. It asks you before it saves a file, runs a command or uses a tool. "
        "That is how you will work all day: Bob proposes, you read, you approve.</p>"
        "<p>IBM says this setting belongs to one task, which is one chat. A new chat starts with the default from the settings. "
        "So set the default too: click the <em>Settings</em> button in the header of the Bob chat, choose <em>Tool Auto-approval</em>, "
        "and turn on <em>Read</em> only. See " + link("auto", "Auto-approve") + ".</p>",
        see="<p>Only <em>Read</em> is on, in this chat and in the default settings.</p>",
        stuck="<p>You cannot find <em>Tool Auto-approval</em>? Skip it. Instead, check <em>Permissions</em> at the start of every new chat. "
              "The first step of each lab reminds you.</p>",
    )
    S7 = step(
        7, "Say hello to Bob", 1,
        "<p>Copy this to the chat and press Enter.</p>" + prompt(P.HELLO),
        see="<p>Bob says it is in <em>IBM i Developer</em> mode. It names your IBM i, its operating system version and your current library. "
            "It may list the rules of this project.</p>",
        stuck="<p>Bob does not know your IBM i? Check step 3. "
              "Bob does not list the rules? That is fine. Lab 1 looks at them again.</p>",
    )
    S8 = step(
        8, "Check Node.js", 1,
        "<p>Lab 3 runs a web service and a web page on your laptop. They need Node.js. Labs 1 and 2 do not. Open a terminal on your laptop (Terminal on a Mac, PowerShell on Windows). Type this and press Enter.</p>"
        + code("node --version\nnpm --version", copy=True),
        see="<p>Two version numbers. The first starts with <code>v22.12</code> or higher, for example <code>v24.1.0</code>. The second is the version of <code>npm</code>, which comes with Node.js. The Vite tool in Lab 3 needs Node.js 20.19 or newer, or 22.12 or newer.</p>",
        stuck="<p><em>command not found</em> means Node.js is not installed. Get it from " + link("nodejs", "nodejs.org") + " and open a new terminal.</p>"
              "<p>You cannot install it on this laptop? Tell your facilitator now. You can still do Labs 1 and 2.</p>",
    )
    body = "".join([
        hero("G", "g", "Setup check",
             "Eight small steps. At the end Bob can read your practice files and your IBM i. Tick each step when it works.",
             [("Time", "10 minutes"), ("Mode", "IBM i Developer"), ("Workspace", "Local (the folder you open)")]),
        steps([S1, S2, S3, S4, S5, S6, S7, S8]),
        note("Done?", "<p>Everyone ready? Then start <a href=\"" + lib.rel(f, "lab-1-modes.html") + "\">Lab 1</a>.</p>"),
    ])
    srcs = sources(f, S("quickstart", "chat", "pp_modes", "pp_workspaces", "auto", "pp_overview", "pp_trouble", "cfi_quickstart"))
    write_page(f, page(f, "Setup check", "G", "g", body, has_ticks=True, srcs=srcs,
                       desc="Open the practice files, connect to IBM i and check that Bob works.", short="Setup check"))


def build():
    index()
    before()
    setup()
