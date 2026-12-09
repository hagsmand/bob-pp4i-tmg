"""Official links used on the pages. Each was opened on 2026-12-08.

Key -> (label shown to the reader, url)
"""
BOB = "https://bob.ibm.com"
PP = BOB + "/docs/ide/premium-packages/bob-for-i/"
IDE = BOB + "/docs/ide/"
RPGDOC = "https://www.ibm.com/docs/en/ssw_ibm_i_74/rzasd/"
CLDOC = "https://www.ibm.com/docs/en/ssw_ibm_i_74/cl/"

U = {
    # IBM Bob Premium Package for i
    "pp_overview": (PP + "bob-for-i-index", "Premium Package for i: Overview"),
    "pp_prereq": (PP + "prerequisites", "Premium Package for i: Prerequisites"),
    "pp_modes": (PP + "modes", "Premium Package for i: Modes"),
    "pp_workspaces": (PP + "workspaces", "Premium Package for i: Workspaces"),
    "pp_understand": (PP + "understand", "Premium Package for i: Understand"),
    "pp_tools": (PP + "tools", "Premium Package for i: Tools"),
    "pp_skills": (PP + "skills", "Premium Package for i: Skills"),
    "pp_slash": (PP + "slash-commands", "Premium Package for i: Slash commands"),
    "pp_workflows": (PP + "workflows", "Premium Package for i: Workflows"),
    "pp_rag": (PP + "retrieval-augmented-generation", "Premium Package for i: Retrieval-augmented generation"),
    "pp_security": (PP + "security-guidelines", "Premium Package for i: Security guidelines"),
    "pp_trouble": (PP + "troubleshooting", "Premium Package for i: Troubleshooting"),
    "pkg_index": (IDE + "premium-packages/pkg-index", "Premium packages: Overview and installing"),
    "blog_ann": (BOB + "/blog/pp_for_i_announcement", "Blog: Premium Package for i is now available"),
    "blog_ibmi": (BOB + "/blog/ibm-i-and-bob", "Blog: Working with IBM i with IBM Bob"),
    "blog_3m": (BOB + "/blog/ibm-i-three-month-update", "Blog: Premium Package for i, three months of shipping"),
    # IBM Bob (general)
    "welcome": (BOB + "/docs/ide", "Welcome to IBM Bob"),
    "install": (IDE + "getting-started/install", "Installing IBM Bob"),
    "quickstart": (IDE + "getting-started/quickstart", "Bob quickstart tutorial"),
    "best": (IDE + "getting-started/best-practices", "Bob best practices"),
    "chat": (IDE + "features/chat-interface", "Bob chat interface"),
    "modes": (IDE + "features/modes", "Bob modes (Agent, Plan, Ask)"),
    "auto": (IDE + "features/auto-approving-actions", "Bob auto-approve"),
    "rollback": (IDE + "features/rollback", "Bob rollback"),
    "ctx": (IDE + "features/context-mentions", "Bob context mentions (@)"),
    "prompts": (IDE + "tutorials/write-effective-prompts", "Write effective prompts for Bob"),
    "diagrams": (IDE + "tutorials/generate-architecture-diagrams", "Tutorial: Generate architecture diagrams"),
    "sec_gen": (IDE + "security/bob-security-guidance", "Bob security guidelines"),
    "residency": (IDE + "security/data-residency", "Bob data residency"),
    "telemetry": (IDE + "configuration/telemetry-data", "Bob telemetry data"),
    "bobcoins": (IDE + "account/bobcoins", "Bobcoins"),
    "signin": (IDE + "account/signing-in", "Signing in to Bob"),
    "firewall": (IDE + "troubleshooting/ts-firewall-rules", "Configuring firewall rules for Bob"),
    "proxy": (IDE + "troubleshooting/ts-proxy", "Configuring proxy settings for Bob"),
    "faq": (IDE + "faq", "Bob frequently asked questions"),
    "changelog": (IDE + "changelog", "Bob changelog"),
    "pricing": (BOB + "/pricing", "Bob pricing"),
    "ibm_product": ("https://www.ibm.com/us-en/products/ai-coding-agent", "IBM page: AI coding agent (IBM Bob)"),
    # Code for IBM i (the open source tool that the package uses to connect)
    "cfi_quickstart": ("https://codefori.github.io/docs/quickstart/", "Code for IBM i: Quick start"),
    "cfi_compile": ("https://codefori.github.io/docs/developing/editing-compiling/", "Code for IBM i: Compile"),
    # IBM i 7.4 documentation
    "rpg_calc": (RPGDOC + "calss.htm", "IBM i 7.4 RPG: Calculation specification (columns)"),
    "rpg_comp": (RPGDOC + "zzcomp.htm", "IBM i 7.4 RPG: COMP"),
    "rpg_sub": (RPGDOC + "zzsub.htm", "IBM i 7.4 RPG: SUB"),
    "rpg_div": (RPGDOC + "zzdiv.htm", "IBM i 7.4 RPG: DIV"),
    "rpg_mvr": (RPGDOC + "zzmvr.htm", "IBM i 7.4 RPG: MVR"),
    "rpg_goto": (RPGDOC + "zzgoto.htm", "IBM i 7.4 RPG: GOTO and TAG"),
    "rpg_seton": (RPGDOC + "zzseton.htm", "IBM i 7.4 RPG: SETON"),
    "rpg_setoff": (RPGDOC + "zzsetof.htm", "IBM i 7.4 RPG: SETOFF"),
    "rpg_plist": (RPGDOC + "zzplist.htm", "IBM i 7.4 RPG: PLIST and PARM"),
    "rpg_exsr": (RPGDOC + "zzexsr.htm", "IBM i 7.4 RPG: EXSR"),
    "rpg_begsr": (RPGDOC + "zzbegsr.htm", "IBM i 7.4 RPG: BEGSR"),
    "rpg_add": (RPGDOC + "zzadd.htm", "IBM i 7.4 RPG: ADD"),
    "rpg_mult": (RPGDOC + "zzmult.htm", "IBM i 7.4 RPG: MULT"),
    "rpg_move": (RPGDOC + "zzmove.htm", "IBM i 7.4 RPG: MOVE"),
    "rpg_ifxx": (RPGDOC + "zzifxx.htm", "IBM i 7.4 RPG: IFxx, ANDxx, ORxx"),
    "rpg_dspec": (RPGDOC + "dsa.htm", "IBM i 7.4 RPG: Standalone field (D specification)"),
    "rpg_lr": ("https://www.ibm.com/docs/en/i/7.4?topic=indicators-last-record-indicator-lr", "IBM i 7.4 RPG: Last record indicator (LR)"),
    "rpg_return": ("https://www.ibm.com/docs/en/i/7.4?topic=codes-return-return-caller", "IBM i 7.4 RPG: RETURN"),
    "cl_wrkptfgrp": (CLDOC + "wrkptfgrp.htm", "IBM i 7.4 CL: WRKPTFGRP"),
    "cl_strtcpsvr": (CLDOC + "strtcpsvr.htm", "IBM i 7.4 CL: STRTCPSVR"),
    # Node.js (not IBM; official docs of the tool)
    "node_test": ("https://nodejs.org/api/test.html", "Node.js: Test runner"),
    "node_cli": ("https://nodejs.org/api/cli.html", "Node.js: Command-line options (--test)"),
    "node_releases": ("https://nodejs.org/en/about/previous-releases", "Node.js: Releases"),
}


def S(*keys):
    """List of (label, url) for the sources() helper."""
    return [(U[k][1], U[k][0]) for k in keys]


def link(key, text=None):
    url, label = U[key]
    return f'<a href="{url}">{text or label}</a>'

U["yt_playlist"] = ("https://www.youtube.com/watch?v=R-BTDZWVUgs&list=PL-aWPAFzESiujUvjbTvduM1WduxVvUN9u", "IBM Bob for IBM i Developers (YouTube playlist, linked from the package troubleshooting page)")
U["mermaid_live"] = ("https://mermaid.live", "Mermaid Live Editor (linked from the Bob diagrams tutorial)")
U["ide_slash"] = (IDE + "features/slash-commands", "Bob slash commands")
U["ide_modes"] = (IDE + "features/modes", "Bob modes")

U["cl_crtbndrpg"] = (CLDOC + "crtbndrpg.htm", "IBM i 7.4 CL: CRTBNDRPG")
U["cl_cpyfrmstmf"] = (CLDOC + "cpyfrmstmf.htm", "IBM i 7.4 CL: CPYFRMSTMF")
U["dl_bob"] = ("https://bob.ibm.com/download", "Download IBM Bob")
U["welcome_docs"] = ("https://bob.ibm.com/docs", "IBM Bob documentation")

U["nodejs"] = ("https://nodejs.org/", "Node.js download page")
U["ibm_sources"] = ("https://bob.ibm.com/llms.txt", "Bob site summary file (llms.txt)")

U["pp_settings"] = (PP + "settings", "Premium Package for i: Settings")
U["start_project"] = (IDE + "tutorials/start-a-project", "Tutorial: Start a project with /init and AGENTS.md")
U["modernize_node"] = (IDE + "tutorials/modernize-nodejs-express-api", "Tutorial: Modernize a Node.js application")
U["bobignore"] = (IDE + "configuration/bobignore", "Ignoring files (.bobignore)")

U["rpg_endsr"] = (RPGDOC + "zzendsr.htm", "IBM i 7.4 RPG: ENDSR")
U["rpg_else"] = (RPGDOC + "zzelse.htm", "IBM i 7.4 RPG: ELSE")
U["rpg_andxx"] = (RPGDOC + "zzandxx.htm", "IBM i 7.4 RPG: ANDxx")
U["rpg_struct"] = (RPGDOC + "strupro.htm", "IBM i 7.4 RPG: Structured programming operations")

U["rpg_arith"] = (RPGDOC + "aroper.htm", "IBM i 7.4 RPG: Arithmetic operations")
U["vscode_nav"] = ("https://code.visualstudio.com/docs/editing/codebasics", "VS Code: Basic editing (Go to Line)")
