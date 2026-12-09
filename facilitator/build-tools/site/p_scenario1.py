"""Scenario 1: make the documents."""
import lib
import prompts as P
from lib import (L, careful, code, do, hero, kbd, note, page, prompt, sources, step, steps, table, ul, write_page)
from urls import S, link


def note_input(nid, label):
    return (f'<div class="fieldrow"><label for="n-{nid}">{label}</label>'
            f'<input class="noteline" id="n-{nid}" type="text" data-note="{nid}" autocomplete="off"></div>')


def build():
    f = "scenario-1-document.html"

    s1 = step(
        1, "Start a fresh chat", 1,
        "<p>Click the <em>+</em> at the top of the chat. This starts a new conversation with an empty memory.</p>"
        "<p>Check that the mode is still <em>IBM i Developer</em>.</p>"
        "<p>Click <em>Permissions</em>. Only <em>Read</em> should be on. A new chat can start with other settings.</p>",
        see="<p>An empty chat. The mode list says <em>IBM i Developer</em>. Only <em>Read</em> is on.</p>",
        stuck="<p>IBM says a new chat clears the context window, so old talk does not mix with the new task. "
              + link("quickstart", "Bob quickstart") + ".</p>",
    )

    s2 = step(
        2, "Read the program yourself", 3,
        "<p>Before Bob does anything, look at the RPG yourself. In the Explorer, open <code>rpg/parkfee.rpgle</code>.</p>"
        + do(f"Read the comments at the top, up to line {L['hdr_end']}. This is all the documentation the team has today.",
             "Scroll down to the code. Do you understand it? Most people do not at first. That is normal.",
             "Write one question about the code. You can ask Bob later.")
        + note_input("q1", "My question"),
        see="<p>About " + str(L["total"]) + " lines. Comments at the top, then the code. The code sits in fixed columns, so it looks odd. "
            "Scenario 2 explains why.</p>",
    )

    s3 = step(
        3, "Ask Bob for a design document", 7,
        "<p>Copy this prompt and press Enter. It follows the example in IBM's launch post for the package.</p>"
        + prompt(P.S1_DESIGN)
        + do("Bob reads the file. <em>Read</em> is on, so Bob does not ask.",
             "Bob may ask to use a skill or a subtask. Click <em>Approve</em>.",
             "Bob asks to save a file. Read the file name. It must be <code>docs/parkfee-design.md</code>. Then click <em>Save</em> or <em>Approve</em>.",
             "Bob asks to run a command? Read it first. If you do not understand it, click <em>Reject</em> and ask your facilitator.")
        + "<p>This takes one to three minutes. Do not stop Bob. Read what it writes while you wait.</p>",
        see="<p>A new file <code>docs/parkfee-design.md</code> in the Explorer, and a short summary in the chat.</p>"
            "<p>The document should have inputs and outputs, steps, rules and at least one diagram.</p>",
        stuck="<p><strong>Bob uses another file name?</strong> Tell Bob: <em>Please save it as docs/parkfee-design.md.</em></p>"
              "<p><strong>Bob asks to change a file in the <code>rpg</code> folder?</strong> Click <em>Reject</em>. Nobody changes the RPG today.</p>"
              "<p><strong>Bob asks you questions?</strong> Answer in short words, or write <em>do what you recommend</em>.</p>",
    )

    s4 = step(
        4, "Look at the document", 4,
        "<p>Show the document as a page. Copy this prompt.</p>" + prompt(P.S1_PREVIEW)
        + "<p>Or open the file and use the Markdown preview of the editor. "
          "If the diagrams show as plain text, IBM suggests a Mermaid add-on from the <em>Extensions</em> view. "
          "You can also paste the text into the " + link("mermaid_live", "Mermaid Live Editor") + ".</p>",
        see="<p>A readable page with headings, tables and a drawing. Click the drawing to make it bigger.</p>"
            "<p>Look for three things:</p>"
            + do("The inputs (minutes, receipt total, member code) and the outputs (fee, return code).",
                 "The steps, in the same order as the code.",
                 "Numbers such as free minutes, price per hour and maximum fee."),
        stuck="<p><strong>The diagram does not draw?</strong> Mermaid is strict. IBM's tutorial says one wrong character can break a diagram. "
              "Use the extra prompt at the end of this page.</p>",
    )

    rule_rows = [
        ["Free minutes at the start", f"line {L['free60']}", note_cell("r1")],
        ["Price for each hour", f"line {L['mult20']}", note_cell("r2")],
        ["Maximum fee", f"lines {L['comp200']} and {L['z200']}", note_cell("r3")],
        ["Extra free time for 500 baht of receipts", f"lines {L['if500']} and {L['add120']}", note_cell("r4")],
        ["Silver member discount", f"lines {L['comps']} and {L['mult09']}", note_cell("r5")],
    ]
    s5 = step(
        5, "Check the document against the code", 5,
        "<p>Bob can write a document that sounds right and is wrong in one place. Check it now.</p>"
        + do("Pick <strong>two rules</strong> from the table.",
             "Read the lines in <code>parkfee.rpgle</code>. The editor shows line numbers on the left.",
             "Find the same rule in Bob's document. Type what the document says.",
             "Is the number the same as in the code?")
        + table(["Rule", "Read these lines in the RPG", "The document says"], rule_rows, "Rules to check", "is-plain"),
        see="<p>You checked two rules with your own eyes.</p>"
            "<p><strong>Found a number that is different?</strong> Good. Use the extra prompt at the end of this page. "
            "Scenario 2 shows why the comments at the top of the RPG cannot always be trusted.</p>",
    )

    s6 = step(
        6, "Run the Business Rules Extraction workflow", 6,
        "<p>IBM i Developer mode has ready-made <em>workflows</em>. A workflow is a list of steps that Bob follows. "
        "Some steps use AI. Some are plain checks. This workflow reads RPG and writes a report for business people.</p>"
        + do("Click <em>Start Workflow</em> at the top of the chat.",
             "Choose the workspace <em>Local</em>. This is the folder you opened.",
             "Click <em>Start</em> next to <em>Business Rules Extraction</em>.",
             "If Bob asks which file to read, choose <code>rpg/parkfee.rpgle</code>. If Bob asks where to save the report, choose the <code>docs</code> folder.",
             "Click <em>Approve</em> when Bob asks to save. Wait until Bob says it is done.")
        + "<p>IBM says this workflow works on RPG II, RPG III, RPG/400, RPGLE and SQLRPGLE source. "
          "It splits the code into parts, reads the parts in parallel and writes one report with up to three Mermaid diagrams.</p>",
        see="<p>A new Markdown report in <code>docs</code>. IBM says it has eight sections. They cover input checks, calculations, decision logic, "
            "data integrity and process flow. Bob also writes a short summary in the chat.</p>",
        stuck="<p><strong>You do not see Start Workflow?</strong> Most IBM i workflows show only when you are connected to an IBM i. "
              "Check the status bar. See " + link("pp_workflows", "Workflows") + ".</p>"
              "<p><strong>It takes more than 5 minutes?</strong> Let it run. Start reading Scenario 2 while you wait.</p>",
        skip=True,
    )

    s7 = step(
        7, "Compare your two documents", 3,
        "<p>You now have two documents about one program. Copy this prompt to see the second one.</p>" + prompt(P.S1_PREVIEW_REPORT)
        + "<p>Look at both documents. Which is easier for a new team member? Which is easier for a business manager?</p>"
        + note_input("cmp", "My answer"),
        see="<p>One document explains <em>how</em> the program works. The other lists <em>which rules</em> it follows. "
            "Both are plain text files, so they are easy to keep in Git.</p>",
        skip=True,
    )

    s8 = step(
        8, "Check what Bob changed", 1,
        "<p>In the chat, find <em>Changed files</em> and click to open the list.</p>"
        "<p>Only files in the <code>docs</code> folder should be there. If <code>rpg/parkfee.rpgle</code> is in the list, "
        "click the <em>rollback</em> button next to that one file. IBM says this puts the file back and tells Bob that you reverted it. "
        "See " + link("rollback", "Rollback") + ".</p>",
        see="<p>Only new files in <code>docs</code>. The RPG file is untouched.</p>",
    )

    extra = (
        "<h2>Extra prompts</h2>"
        '<div class="extra"><span class="callout-title">If the document and the code disagree</span>'
        "<p>Use this if you found a wrong number in step 5.</p>" + prompt(P.S1_FIX) + "</div>"
        '<div class="extra"><span class="callout-title">If a diagram does not draw</span>'
        + prompt(P.S1_DIAGRAM_FIX) + "</div>"
    )

    learn = note(
        "What you learned",
        "<ul>"
        "<li>Bob reads RPG source in a local folder and writes a design document in plain words.</li>"
        "<li>A workflow follows the same steps every time, so you get the same kind of result each time.</li>"
        "<li>Bob writes a first draft. You check it against the code.</li>"
        "</ul>",
    )

    body = "".join([
        hero("1", "1", "Scenario 1: Make the documents",
             "Nobody wrote down what PARKFEE does. Today you ask Bob to do it. Then you check the result.",
             [("Time", "30 minutes"), ("Mode", "IBM i Developer"), ("Bob makes", "A design document and a business rules report"),
              ("You do", "The check")]),
        careful("Before you start",
                "<p>Bob will ask to save files. Click <em>Save</em> only when the file is inside the <code>docs</code> folder. "
                "Nobody changes files in the <code>rpg</code> folder today.</p>"),
        steps([s1, s2, s3, s4, s5, s6, s7, s8]),
        learn,
        extra,
    ])
    srcs = sources(f, S("pp_workflows", "pp_modes", "blog_ann", "blog_ibmi", "diagrams", "ctx", "chat", "auto", "rollback"))
    write_page(f, page(f, "Scenario 1: Make the documents", "1", "1", body, has_ticks=True, srcs=srcs,
                       desc="Ask Bob to write a design document and a business rules report from an RPG program.",
                       short="Scenario 1: Make the documents"))


def note_cell(nid):
    return f'<input class="noteline" type="text" data-note="{nid}" aria-label="What the document says" autocomplete="off">'
