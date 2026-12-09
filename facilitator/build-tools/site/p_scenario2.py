"""Scenario 2: ask Bob why (explain the RPG)."""
import lib
import prompts as P
from lib import (L, both, careful, do, hero, kbd, note, note_input, page, prompt, reveal, ruler_multi, rules_rows, sources,
                 step, steps, table, trace, ul, walk_rows, write_page)
from urls import S, link


def build():
    f = "scenario-2-explain.html"

    s1 = step(
        1, "Start a fresh chat", 1,
        "<p>Click the <em>+</em> at the top of the chat. Stay in <em>IBM i Developer</em> mode.</p>"
        "<p>Click <em>Permissions</em>. Only <em>Read</em> should be on. A new chat can start with other settings.</p>",
        see="<p>An empty chat. The mode is <em>IBM i Developer</em>. Only <em>Read</em> is on.</p>",
        stuck="<p><strong>Why not Ask mode?</strong> IBM says to use the two IBM i modes for questions about IBM i. "
              "They have tools to search IBM i documents. " + link("pp_modes", "Modes") + ".</p>",
    )

    s2 = step(
        2, "Get an overview", 3,
        "<p>Copy this prompt. Press Enter.</p>" + prompt(P.S2_OVERVIEW),
        see="<p>Bob writes three short parts: what the program does, its steps in order, and its inputs and outputs. "
            "The inputs are minutes, receipt total and member code. The outputs are the fee and a return code.</p>",
        stuck="<p>Bob's answer is too long? Add: <em>Please use only 10 lines.</em></p>",
    )

    cols = table(
        ["Columns", "Part of the line", "Line %d" % L["comp41"], "Line %d" % L["sub"]],
        [["9–11", "Conditioning indicators: run this line only if the switch is ON", "", "41"],
         ["12–25", "Factor 1: the first value", "MINS", "MINS"],
         ["26–35", "Operation: what to do", "COMP", "SUB"],
         ["36–49", "Factor 2: the second value", "FREEM", "FREEM"],
         ["50–63", "Result field: where the answer goes", "", "BILLM"],
         ["71–76", "Resulting indicators: switches that this line sets", "41", ""]],
        "Where each part of a line goes", "is-plain is-top")

    switches = table(
        ["Switch", "Means", "Set on line", "Used on line"],
        [["41", "Minutes parked are more than the free minutes", str(L["comp41"]), str(L["sub"])],
         ["42", "Minutes are left over after whole hours", str(L["comp42"]), str(L["add1"])],
         ["43", "The fee is more than the maximum", str(L["comp200"]), str(L["z200"])],
         ["44", "The member code is S (Silver)", str(L["comps"]), str(L["mult09"])],
         ["90", "The input is bad", f"{L['chk_set90_a']} and {L['chk_set90_b']}", f"{L['goto']} and {L['move_e']}"]],
        "The switches in PARKFEE", "is-plain is-top")

    s3 = step(
        3, "Learn to read the columns", 4,
        "<p>RPG written in the old fixed format puts every part of a line in a fixed place. "
        "This is why the code looks like a table. Here are two lines of PARKFEE under a ruler. "
        "The parts that hold code are marked in yellow.</p>"
        + ruler_multi([L["comp41"], L["sub"]], "Two lines of PARKFEE under a column ruler")
        + "<p>Use the table to read them. IBM lists the columns in the " + link("rpg_calc", "calculation specification") + ".</p>"
        + cols
        + note("A switch has a number",
               "<p>RPG uses numbered <em>indicators</em>. An indicator is a switch with a number. It is ON or OFF. "
               "One line sets the switch. A later line looks at it. " + link("rpg_comp", "COMP") + " sets indicators in columns 71–76. "
               "Here are the switches in PARKFEE.</p>")
        + switches
        + "<p>Now ask Bob to explain the same three lines.</p>" + prompt(P.S2_LINES),
        see="<p>Bob says: line %d sets BILLM to 0. Line %d compares MINS with FREEM and turns switch 41 on if MINS is bigger. "
            "Line %d runs only if 41 is on. It puts MINS minus FREEM in BILLM.</p>" % (L["z0billm"], L["comp41"], L["sub"]),
        stuck="<p>Bob says something else? Look at the table and decide who is right. You are the checker.</p>",
    )

    t = trace(130, 0, "N")
    rows, _ = walk_rows(130, 0, "N")
    walk_table = table(["Line", "What happens", "Result"], [[a, b, c] for a, b, c in rows], "One car, step by step", "is-plain is-top")
    s4 = step(
        4, "Follow one car through the code", 5,
        "<p>Remember the driver from the story. She parked 130 minutes. She had no shop receipt. She is not a member. "
        "She paid 40 baht. She says it should be 20.</p>"
        "<p>Ask Bob to follow her car through the code.</p>" + prompt(P.S2_WALK)
        + "<p>Try to guess the answer before you read Bob's: how many minutes does she pay for?</p>"
        + reveal("Show the steps to check Bob's answer", walk_table
                 + f"<p>Result: fee <strong>{t['FEE']}</strong> baht. The driver pays for {t['BILLM']} minutes. "
                   f"That is {t['HOURS1']} full hour and {t['REMN']} minutes more, so 2 hours are charged.</p>"),
        see=f"<p>Bob shows a table with the values of FREEM, BILLM, HOURS and REMN after each step. The last number is a fee of "
            f"<strong>{t['FEE']}</strong> baht.</p>",
        stuck="<p>Your numbers are different from the table? Ask Bob: <em>Show me the line that gives this number.</em></p>",
    )

    s5 = step(
        5, "Find the old comments that are wrong", 6,
        "<p>The program has a block of comments at the top (lines 1 to %d). The team has trusted them for years. "
        "Ask Bob to check them against the code.</p>" % L["hdr_end"] + prompt(P.S2_COMPARE)
        + "<p>Do not only trust Bob. For each difference, <strong>open the code and read the line yourself</strong>. "
          "The editor shows line numbers on the left. Press " + kbd("Ctrl") + " + " + kbd("G") + " on Windows, "
          + kbd("Control") + " + " + kbd("G") + " on a Mac, then type the line number.</p>"
        + reveal("Show the two differences", table(
            ["What the comment says", "What the code does", "Line"],
            [[f"First 90 minutes are free (line {L['c_free']})", "The code gives 60 free minutes first", str(L["free60"])],
             [f"Maximum fee is 250 baht (line {L['c_max']})", "The code stops at 200 baht", f"{L['comp200']} and {L['z200']}"]],
            "Two comments that are not true any more", "is-plain is-top")
            + f"<p>The comments also leave things out. They do not say how much a receipt gives (120 or 240 more minutes). "
              f"They do not say what Silver gets (10 percent off). They do not say what Gold gets (60 more free minutes).</p>"
              f"<p>The change log on line {L['c_log']} says <em>FREE TIME CHANGED</em> in 2017. That may be when the comment became old. "
              f"The file cannot tell us.</p>")
        + careful("Who is right?",
                  "<p>The code is what runs today. It gives 60 free minutes. But the car park sign says 90. "
                  "Which one is the rule of the business? That is a question for the car park manager. "
                  "<strong>Bob can tell you what the code does. Bob cannot tell you what the business wants.</strong></p>"),
        see=f"<p>A table with at least two lines. Bob should find the free time (comment {90}, code {60}) and the maximum fee "
            f"(comment {250}, code {200}). Bob may find more.</p>"
            "<p>Bob missed one? Ask: <em>Did you check the maximum fee?</em> This is why you read the code too.</p>",
        stuck="<p>Bob says all comments are right? Ask: <em>Show me the line of code for each rule in the comments.</em></p>",
    )

    odd1, odd2 = both(200, 0, "g"), both(100, -50, "N")
    s6 = step(
        6, "Find the odd rules", 3,
        "<p>Every old program has odd rules. Ask Bob about two of them.</p>" + prompt(P.S2_ODD),
        see=f"<p>Bob should say:</p><ul>"
            f"<li>A small letter <em>g</em> is not a valid member code. Only the capital letters N, S and G pass the check "
            f"(lines {L['chk_ifne']}–{L['chk_set90_b']}). The result is fee {odd1[0]} and return code {odd1[1]}.</li>"
            f"<li>A receipt total of -50 is not checked. It simply gives no bonus, so the car pays as if there was no receipt "
            f"(fee {odd2[0]} for 100 minutes). The return code is {odd2[1]}.</li></ul>"
            "<p>Bob lists these rules. It does not fix them. In Scenario 3 the JavaScript keeps them.</p>",
        skip=True,
    )

    s7 = step(
        7, "Ask what a change would touch", 3,
        "<p>The mall wants to raise the price from 20 to 25 baht an hour. Ask Bob where the change goes.</p>" + prompt(P.S2_IMPACT)
        + reveal("Show hints to check Bob's answer",
                 ul(f"The price is on line {L['mult20']} (<code>MULT 20</code>). The comment on line {L['c_rate']} also says 20.",
                    f"The maximum is on lines {L['comp200']} and {L['z200']}. It stays at 200, but it is reached sooner: "
                    "after 8 hours instead of 10 (8 × 25 = 200).",
                    "Look at the Silver discount too. Ask Bob what 10 percent off a fee of 25 gives, and whether it is a whole number.")),
        see="<p>Bob names line %d, and it should also mention the maximum fee. A good answer says what it could not check. "
            "For example: other programs that call PARKFEE.</p>" % L["mult20"],
        skip=True,
    )

    extra = (
        "<h2>If you finish early</h2>"
        '<div class="extra"><span class="callout-title">Ask Bob to review the code</span>'
        "<p>IBM i Developer mode has a command <code>/review_rpg</code>. It checks an RPG source file and lists problems "
        "from critical to minor, and ideas to modernize. Type the command. If Bob asks which file, answer <code>rpg/parkfee.rpgle</code>. "
        "Read the answer. Do not let Bob change the file.</p>"
        + prompt(P.S2_REVIEW) + "</div>"
    )

    learn = note(
        "What you learned",
        "<ul>"
        "<li>Bob can explain old RPG line by line, in simple words.</li>"
        "<li>Bob can follow one real case through the code and show each value.</li>"
        "<li>Old comments can be wrong. The code is the truth about what runs. The business decides what is right.</li>"
        "</ul>",
    )

    body = "".join([
        hero("2", "2", "Scenario 2: Ask Bob why",
             "The driver paid 40 baht. Why? Today you ask Bob to explain the code, and you check the answers.",
             [("Time", "25 minutes"), ("Mode", "IBM i Developer, Read only"), ("You ask", "Bob answers"), ("Nobody changes", "any file")]),
        careful("A reminder",
                "<p>Your permissions allow Bob to read only. Every prompt in this part says <em>Do not change any file</em>.</p>"
                "<ul><li>Bob asks to use a skill, or to search the IBM i documents? Click <em>Approve</em>. That is safe.</li>"
                "<li>Bob asks to save a file or run a command? Click <em>Reject</em>.</li></ul>"),
        steps([s1, s2, s3, s4, s5, s6, s7]),
        learn,
        extra,
    ])
    srcs = sources(f, S("pp_modes", "pp_tools", "pp_skills", "pp_slash", "pp_rag", "ctx", "rpg_calc", "rpg_comp", "rpg_sub", "rpg_div",
                        "rpg_mvr", "rpg_plist", "rpg_exsr", "rpg_endsr", "rpg_ifxx", "rpg_struct", "vscode_nav"))
    write_page(f, page(f, "Scenario 2: Ask Bob why", "2", "2", body, has_ticks=True, srcs=srcs,
                       desc="Ask Bob to explain an RPG program, follow one car through the code and find comments that are wrong.",
                       short="Scenario 2: Ask Bob why"))
