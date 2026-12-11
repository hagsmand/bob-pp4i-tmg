"""Lab 2: teach Bob your way (MCP server, custom mode, skill)."""
import os

import lib
import prompts as P
from lib import careful, code, do, hero, note, note_input, page, prompt, sources, step, steps, table, write_page
from urls import S, link

REF = os.path.join(lib.MASTER, "reference")
MCP_BASE = lib.kit.MCP_URL[: -len("/mcp")]


def ref(name):
    return open(os.path.join(REF, name), encoding="ascii").read()


def build():
    f = "lab-2-skills-mcp.html"
    skill_md = ref("change-note-SKILL.md")
    modes_yaml = ref("custom_modes.yaml")
    mcp_json = ref("mcp.json")

    s1 = step(
        1, "Connect a tool server (MCP)", 4,
        "<p>MCP is a standard way for Bob to use tools that live outside Bob. "
        "IBM compares it to a USB-C port: any compatible AI can plug in to any MCP server. "
        "Your facilitator runs a small MCP server named <code>mall-tariff</code> on the internet. It knows the <strong>official tariff</strong> of the car park. "
        "You install nothing. You only give Bob its web address.</p>"
        "<p>First, open this address in your browser. Wait until the page says <code>ok</code>. "
        "The first visit can take up to a minute, because the free server sleeps when nobody uses it.</p>"
        + code(MCP_BASE + "/health", copy=True)
        + do("Click the gear icon in the Bob panel, then <em>MCP</em> in the left list.",
             "Click <em>Edit Project MCP</em>. Bob opens <code>.bob/mcp.json</code> (it makes the file if it is not there).",
             "Replace everything in the file with the text below. Save the file.",
             "Look at the list of MCP servers.")
        + code(mcp_json, copy=True)
        + "<p>The word <code>streamable-http</code> tells Bob to talk to the server over the web. Leave <em>Always allow</em> off. Bob must ask you before it uses the tools.</p>",
        see="<p><code>mall-tariff</code> in the list, with a green dot. Open it. It has two tools: <code>get_tariff</code> and <code>official_fee</code>.</p>",
        stuck="<p><strong>Red dot or a time-out?</strong> The free server was asleep. Open the address above in your browser again. "
              "Wait for <code>ok</code>. Then click the restart button next to the server in Bob.</p>"
              "<p><strong>The page in your browser does not open?</strong> Your network may block it. Tell your facilitator.</p>"
              "<p>The file has the line <code>protocolNegotiation</code> set to <code>legacy</code>. IBM says this helps when a web server times out with "
              "<em>MCP connection timed out after 10000ms</em>. IBM's settings are in " + link("mcp_bob", "MCP in Bob") + ".</p>",
    )

    s2 = step(
        2, "Ask Bob to use the tool", 3,
        "<p>Stay in <em>IBM i Developer</em> mode. Start a new task with <em>+</em>.</p>" + prompt(P.L2_TARIFF)
        + "<p>Bob asks to use the tool <code>get_tariff</code> from <code>mall-tariff</code>. Read the request. Click <em>Approve</em>.</p>",
        see="<p>A table with the official tariff: 90 free minutes, receipt bonuses 120 and 240, Gold 60, 20 baht for each started hour, "
            "maximum 250 baht, Silver 10 percent off.</p>"
            "<p>Bob did not guess these numbers. They came from the tool.</p>",
        stuck="<p>Bob says it has no such tool? Open the MCP settings and check the dot of the server (step 1). "
              "Start a new task. A new task loads the tools again.</p>",
    )

    s3 = step(
        3, "Let Bob compare the program with the tariff", 4,
        "<p>Now Bob uses two sources: the tool and the program.</p>" + prompt(P.L2_COMPARE)
        + do("Read the table. Look at the column <em>Same?</em>.",
             "Find the rows with <em>No</em>. How many are there?")
        + note_input("diff", "Number of rules that are different"),
        see="<p>Two rows are different: <strong>free minutes</strong> (program 60, tariff 90) and <strong>maximum fee</strong> (program 200, tariff 250). "
            "The other rules are the same.</p>",
        stuck="<p>Bob finds more or fewer differences? Bob is not the same every time. Ask: <em>Check the receipt bonuses and the Gold bonus again, one by one.</em></p>",
    )

    s4 = step(
        4, "The driver's car", 2,
        "<p>Now go back to the story.</p>" + prompt(P.L2_STORY),
        see="<p>The tool says <strong>20 baht</strong>. The program says <strong>40 baht</strong>. "
            "The official tariff is the sign at the gate, so the driver is right. Lab 3 moves the program to Node.js, and the tariff becomes the law of the new code.</p>",
    )

    s5 = step(
        5, "Make your own mode: Tariff Auditor", 5,
        "<p>A custom mode is a role that you design: what Bob is, and which tools it may use. "
        "You make a mode for an auditor. It may read files and use MCP tools. It may <strong>not</strong> edit files or run commands.</p>"
        + do("Open <em>Bob Settings</em> (gear icon), then <em>Modes</em>.",
             "Click the <em>+</em> button to make a new mode.",
             "Name: <code>Tariff Auditor</code>. Slug: <code>tariff-auditor</code>. Save location: <em>Project</em>.",
             "Role definition: <em>You are Bob, a careful auditor for the Demo Mall car park. You compare programs and documents with the official tariff "
             "from the mall-tariff MCP server. You report differences in plain business English. You never change files and you never run commands.</em>",
             "Tools: turn on <em>Read</em>, <em>MCP</em> and <em>Skill</em>. Leave <em>Edit</em> and <em>Execute</em> (run commands) off.",
             "Click <em>Save</em>.")
        + "<p>You can also copy this text to <code>.bob/custom_modes.yaml</code> instead. It makes the same mode.</p>"
        + code(modes_yaml, copy=True),
        see="<p>The mode list now shows <em>Tariff Auditor</em>.</p>",
        stuck="<p>The mode does not show up? A slug may use only letters, numbers and hyphens, and it must be unique. "
              "A wrong line in the YAML file can stop all custom modes from loading. " + link("custom_modes", "Custom modes") + ".</p>",
    )

    s6 = step(
        6, "Use the mode, and try to break it", 3,
        "<p>Start a new task. Choose <em>Tariff Auditor</em>. Copy the first prompt. Bob uses the tool for three cars.</p>"
        + prompt(P.L2_AUDITOR_CHECK)
        + "<p>Now ask the auditor for a change that it should not make.</p>" + prompt(P.L2_AUDITOR_TRY),
        see="<p>First: a table with three fees (<strong>0</strong>, <strong>198</strong> and <strong>0</strong>). "
            "Then: Bob says it cannot change the file in this mode. It has no edit tool.</p>"
            "<p>This is how a team makes a safe role: the tools decide what is possible, not the good manners of the AI.</p>",
        stuck="<p>Bob wants to edit the file anyway? Check the mode settings. <em>Edit</em> must be off. Click <em>Reject</em> and start a new task.</p>",
    )

    s7 = step(
        7, "Teach Bob a skill: change notes", 4,
        "<p>A skill is a written recipe that Bob follows. You write it once. Bob uses it every time it fits, or when you type its name. "
        "Make a skill that writes your team's change note.</p>"
        + do("Open <em>Bob Settings</em>, then <em>Skills</em>. Click <em>+</em>.",
             "Skill name: <code>change-note</code>. Scope: this project. Turn on <em>Allow Bob to use this skill</em>.",
             "Paste the text below into the box for instructions. The first lines are the name and the description. Bob reads the description to decide when to use the skill.",
             "Click <em>Create</em>.")
        + code(skill_md, copy=True)
        + "<p>Bob saves it as <code>.bob/skills/change-note/SKILL.md</code>. You use it in Lab 3.</p>",
        see="<p><code>change-note</code> in the list of skills, with the location of your project.</p>",
        stuck="<p>IBM's tutorial makes a different skill the same way. You can also type <code>/create-skill</code> in the chat for a guided set-up. "
              + link("tut_skills", "Tutorial: Use skills") + ".</p>",
    )

    learn = note(
        "What you learned",
        "<ul>"
        "<li><strong>MCP</strong> lets Bob use a tool that is not part of Bob. Bob asks you before it uses the tool, unless you turn on <em>Always allow</em>.</li>"
        "<li>A <strong>custom mode</strong> sets the role and the tools. A mode without the edit tool cannot edit.</li>"
        "<li>A <strong>skill</strong> is a recipe in a text file. Your team can keep it in Git next to the code.</li>"
        "<li>The tariff came from a tool, so Bob did not guess it.</li>"
        "</ul>",
    )

    safe = careful(
        "About MCP servers",
        "<p>IBM says: use only MCP servers from sources you trust, and read the code first. "
        "The code of this one is short and public (" + link("repo_server", "server.js") + "). It does not read files, call other servers or start other programs. "
        "It runs on the internet, so it receives what Bob sends to its tools. Here that is only the minutes, the receipt total and the member code of made-up cars. "
        "Never put a password in an MCP settings file. Never send real company data to a tool server that you do not run yourself.</p>",
    )

    body = "".join([
        hero("2", "2", "Lab 2: Teach Bob your way",
             "Give Bob a tool, a role and a recipe. Bob then knows the official tariff, works as an auditor that cannot edit, and writes notes in your format.",
             [("Time", "25 minutes"), ("Bob features", "MCP server, custom mode, skill"), ("Needs", "The internet. Nothing to install"),
              ("You do", "Set up and try. No code to write.")]),
        safe,
        steps([s1, s2, s3, s4, s5, s6, s7]),
        learn,
    ])
    srcs = sources(f, S("mcp_what", "mcp_bob", "tut_mcp", "mcp_tools", "mcp_transports", "repo_server", "custom_modes", "rules", "skills", "tut_skills", "pp_skills", "pp_modes"))
    write_page(f, page(f, "Lab 2: Teach Bob your way", "2", "2", body, has_ticks=True, srcs=srcs,
                       desc="Connect an MCP server, make a custom mode and write a skill for Bob.",
                       short="Lab 2: Teach Bob your way"))
