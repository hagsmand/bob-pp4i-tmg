"""Lab 1: meet Bob's modes."""
import lib
import prompts as P
from lib import careful, do, hero, note, note_input, page, prompt, sources, step, steps, table, write_page
from urls import S, link


def build():
    f = "lab-1-modes.html"

    s1 = step(
        1, "Ask mode: Bob that only reads", 4,
        "<p>Click the <em>+</em> at the top of the chat to start a new task. Open the mode list and choose <em>Ask</em>.</p>"
        "<p>Ask mode is a built-in mode. IBM says it is for questions and explanations, and it has no tool to edit files or run commands.</p>"
        + prompt(P.L1_RULES)
        + do("Read the answer. Bob should list the rules of this practice folder, for example: change only what I ask, "
             "the official tariff is right, use simple English.",
             "Now type: <em>Add a line to README.txt that says hello.</em>",
             "Bob cannot do it. Ask mode has no edit tool. This is the point of a mode."),
        see="<p>The rules, with the file name they come from (<code>AGENTS.md</code> or <code>.bob/rules</code>). "
            "Then an answer that says Bob cannot change files in this mode.</p>",
        stuck="<p><strong>Bob does not know the rules?</strong> That is okay. Say so to your facilitator and go on. "
              "The next steps do not need them.</p>"
              "<p>IBM says rules in <code>.bob/rules/</code> apply to all modes. See " + link("rules", "Custom rules") + ".</p>",
    )

    s2 = step(
        2, "IBM i Developer mode: Bob that knows your system", 3,
        "<p>Open the mode list. Choose <em>IBM i Developer</em>. This mode comes from the Premium Package for i.</p>"
        + prompt(P.L1_CONTEXT)
        + "<p>You did not tell Bob anything about your system. IBM says that in this mode Bob adds the details of your connection "
          "to every task: host, user, operating system version, current library and library list.</p>",
        see="<p>The name of your IBM i, the version of IBM i, and your current library. Bob did not ask you for any of it.</p>",
        stuck="<p>Bob says it has no connection? Go back to the setup check, step 3.</p>",
    )

    s3 = step(
        3, "Look inside a mode", 3,
        "<p>A mode is a role plus a set of tools. Look at one.</p>"
        + do("Click the gear icon in the Bob panel to open <em>Bob Settings</em>.",
             "Click <em>Modes</em> in the left list. Find <em>IBM i Developer</em>.",
             "Read the role, and the tool groups that it can use.",
             "Do the same for <em>Ask</em>. What is different?")
        + note_input("modes", "One tool group that Ask does not have"),
        see="<p>IBM i Developer has <em>read</em>, <em>edit</em>, <em>execute</em>, <em>mcp</em>, <em>todo</em>, <em>subtask</em> and <em>skill</em>. "
            "Ask has no <em>edit</em> and no <em>execute</em>.</p>"
            "<p>You can change any mode here, or make your own. You do that in Lab 2.</p>",
        stuck="<p>You cannot find the Modes tab? Use the gear icon in the Bob panel. "
              "The <em>Open Settings (UI)</em> command in the Command Palette opens the editor settings, which do not have the Modes tab. "
              + link("custom_modes", "Custom modes") + ".</p>",
        skip=True,
    )

    s4 = step(
        4, "A slash command: review the program", 5,
        "<p>A slash command is a ready-made prompt. IBM's package adds four. Switch back to <em>IBM i Developer</em>, then type this and press Enter.</p>"
        + prompt("/review_rpg " + P.L1_REVIEW_PATH, "Type this to Bob")
        + do("Bob reads the file and writes a review. It does not change anything.",
             "While Bob works, look at the chat. Bob loads <em>skills</em> by itself. A skill is a recipe file. "
             "You may see names such as <code>rpg-primer-basics</code>. You did not ask for them. IBM says Bob loads the skills that fit the job.",
             "Look at the headings: <em>Detected Format</em>, <em>Summary</em>, <em>Critical Issues</em>, <em>Major Issues</em>, <em>Minor Issues</em>, "
             "<em>Modernization Roadmap</em>.",
             "You do not need to understand the code words. Read the <em>Summary</em> and the first <em>Critical</em> or <em>Major</em> issue.",
             "Copy this prompt. Bob puts that issue in business words.")
        + prompt(P.L1_FINDING)
        + note_input("skill1", "Name of one skill that Bob loaded"),
        see="<p>A structured review and then two short sentences that a car park manager can read.</p>"
            "<p>In the chat, a line that says Bob loaded a skill, for example <code>rpg-primer-basics</code>. "
            "IBM's package comes with many skills for RPG, CL, SQL and more. In Lab 2 you write one of your own.</p>",
        stuck="<p>Bob asks for the file? Type <code>" + P.L1_REVIEW_PATH + "</code>.</p>"
              "<p>The command is in " + link("pp_slash", "Slash commands") + ". It needs your IBM i connection.</p>"
              "<p>No skill name in the chat? Bob may show it only in the steps it collapsed. Open the steps. "
              "The list of skills is in " + link("pp_skills", "Skills") + ".</p>",
    )

    s5 = step(
        5, "A workflow: Business Rules Extraction", 8,
        "<p>A workflow is a list of steps that Bob follows the same way every time. Some steps use AI. Some are plain checks. "
        "This one reads a program and writes a report for business people.</p>"
        + do("Click the <em>Start Workflow</em> button at the top of the chat.",
             "Choose the workspace <em>Local</em>. This is the folder you opened.",
             "Click <em>Start</em> next to <em>Business Rules Extraction</em>, then <em>Get Started</em>.",
             "Choose <code>rpg/parkfee.rpgle</code> when Bob asks for a file.",
             "When Bob asks where to save the report, keep the suggestion or choose the <code>docs</code> folder. Click <em>Continue</em>.",
             "When it says <em>Report Saved</em>, click <em>Open File</em>.")
        + "<p>This takes a few minutes. IBM says Bob splits the program into parts, reads the parts in parallel, and writes one report with up to "
          "three Mermaid diagrams. Use the wait to read the next step.</p>",
        see="<p>A Markdown report with headings, tables and a diagram. Bob also tells you where it saved the file.</p>",
        stuck="<p><strong>No <em>Start Workflow</em> button?</strong> IBM says most IBM i workflows show only when Bob is connected to an IBM i. "
              "Check the status bar. See " + link("pp_workflows", "Workflows") + ".</p>"
              "<p><strong>Bob offers a different file or library?</strong> Choose the local file <code>rpg/parkfee.rpgle</code>.</p>"
              "<p><strong>The diagram shows as plain text?</strong> Use the Markdown <em>Preview</em> button of the editor. "
              "IBM suggests a Mermaid add-on from <em>Extensions</em>, or the " + link("mermaid_live", "Mermaid Live Editor") + ".</p>",
    )

    s6 = step(
        6, "Read the report like a manager", 5,
        "<p>Do not read the RPG. Read the report. Copy this prompt to put the numbers that decide the fee in one table.</p>"
        + prompt(P.L1_REPORT)
        + "<p>Now look at the sign at the gate. The sign says: <strong>first 90 minutes free</strong> and <strong>maximum fee 250 baht</strong>.</p>"
        + note_input("free", "Free minutes in the report")
        + note_input("max", "Maximum fee in the report"),
        see="<p>Most likely: <strong>60</strong> free minutes and a maximum fee of <strong>200</strong>. That is what the code does. The sign says 90 and 250.</p>"
            "<p>If Bob wrote 90 and 250, it copied the old comments at the top of the program. That is a finding too: "
            "the comments and the code do not agree. Lab 2 settles it with the official tariff.</p>",
        stuck="<p>The report has other numbers than these? Bob is not the same every time. Ask your facilitator. "
              "Check the numbers in the table, not the words.</p>",
    )

    s7 = step(
        7, "Check what Bob changed", 2,
        "<p>In the chat, find <em>Changed files</em>. Open the list.</p>"
        "<p>Only new files should be there, for example the report in <code>docs</code>. "
        "The review and the questions did not change <code>rpg/parkfee.rpgle</code>.</p>"
        "<p>If an unwanted file is on the list, click the <em>rollback</em> button next to it. "
        "IBM says this puts the file back and tells Bob that you did it. See " + link("rollback", "Rollback") + ".</p>",
        see="<p>No change to <code>rpg/parkfee.rpgle</code>.</p>",
        skip=True,
    )

    learn = note(
        "What you learned",
        "<ul>"
        "<li>A <strong>mode</strong> is a role with a set of tools. <em>Ask</em> only reads. <em>IBM i Developer</em> knows your system and can also write and run.</li>"
        "<li><strong>Rules</strong> in the project folder make Bob follow your team's way in every mode.</li>"
        "<li>A <strong>slash command</strong> and a <strong>workflow</strong> are ready-made jobs. You get the same kind of answer each time.</li>"
        "<li>You can check Bob's work by its numbers. You do not need to know the code.</li>"
        "</ul>",
    )

    extra = (
        "<h2>If you finish early</h2>"
        '<div class="extra"><span class="callout-title">Draw the design</span>'
        "<p>Ask Bob for a design document with Mermaid diagrams. Switch to Plan mode first.</p>"
        + prompt("Read @/rpg/parkfee.rpgle. Write a short design document with one Mermaid flow diagram "
                 "to docs/parkfee-design.md. Use simple English. Do not change any other file.")
        + "</div>"
    )

    body = "".join([
        hero("1", "1", "Lab 1: Meet Bob's modes",
             "Bob has different roles for different jobs. You try three of them, a slash command and a workflow, "
             "and you find out why the driver paid 40 baht.",
             [("Time", "30 minutes"), ("Modes", "Ask, IBM i Developer"), ("Bob features", "Modes, rules, a slash command, a workflow"),
              ("You do", "Read Bob's results. No RPG needed.")]),
        careful("Before you start",
                "<p>Bob reads files and writes reports in this lab. It must not change <code>rpg/parkfee.rpgle</code>. "
                "Keep <em>Permissions</em> on <em>Read</em> only. Bob asks you before it saves a file.</p>"),
        steps([s1, s2, s3, s4, s5, s6, s7]),
        learn,
        extra,
    ])
    srcs = sources(f, S("modes", "pp_modes", "custom_modes", "rules", "pp_slash", "pp_skills", "pp_workflows", "pp_workspaces", "chat", "auto",
                        "rollback", "diagrams", "ide_slash"))
    write_page(f, page(f, "Lab 1: Meet Bob's modes", "1", "1", body, has_ticks=True, srcs=srcs,
                       desc="Try Bob's Ask and IBM i Developer modes, a slash command and a workflow on one program.",
                       short="Lab 1: Meet Bob's modes"))
