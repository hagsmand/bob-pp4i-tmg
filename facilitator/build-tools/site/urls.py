"""Official links used on the pages. Each was opened on 2026-12-08 or 2026-12-09.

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
    # IBM i 7.4 documentation
    "cl_wrkptfgrp": (CLDOC + "wrkptfgrp.htm", "IBM i 7.4 CL: WRKPTFGRP"),
    "cl_strtcpsvr": (CLDOC + "strtcpsvr.htm", "IBM i 7.4 CL: STRTCPSVR"),
    # Node.js (not IBM; official docs of the tool)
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
U["dl_bob"] = ("https://bob.ibm.com/download", "Download IBM Bob")
U["welcome_docs"] = ("https://bob.ibm.com/docs", "IBM Bob documentation")

U["nodejs"] = ("https://nodejs.org/", "Node.js download page")
U["ibm_sources"] = ("https://bob.ibm.com/llms.txt", "Bob site summary file (llms.txt)")

U["pp_settings"] = (PP + "settings", "Premium Package for i: Settings")
U["start_project"] = (IDE + "tutorials/start-a-project", "Tutorial: Start a project with /init and AGENTS.md")
U["bobignore"] = (IDE + "configuration/bobignore", "Ignoring files (.bobignore)")

# Added 2026-12-09 for the labs on modes, skills, MCP, compile and deploy
U["skills"] = (IDE + "features/skills", "Bob skills")
U["tut_skills"] = (IDE + "tutorials/use-skills", "Tutorial: Use skills")
U["custom_modes"] = (IDE + "configuration/custom-modes", "Bob custom modes")
U["rules"] = (IDE + "configuration/rules", "Bob custom rules")
U["mcp_what"] = (IDE + "configuration/mcp/understanding-mcp", "Understanding MCP")
U["mcp_bob"] = (IDE + "configuration/mcp/mcp-in-bob", "MCP in Bob")
U["tut_mcp"] = (IDE + "tutorials/mcp-server-integration", "Tutorial: MCP server integration")
U["mcp_life"] = ("https://modelcontextprotocol.io/specification/2025-06-18/basic/lifecycle", "MCP specification: Lifecycle")
U["mcp_transports"] = ("https://modelcontextprotocol.io/specification/2025-06-18/basic/transports", "MCP specification: Transports")
U["mcp_tools"] = ("https://modelcontextprotocol.io/specification/2025-06-18/server/tools", "MCP specification: Tools")
U["ibmi_mcp"] = ("https://github.com/IBM/ibmi-mcp-server", "IBM i MCP server (IBM, on GitHub)")
U["cfi_deploy"] = ("https://codefori.github.io/docs/developing/local/getting-started/", "Code for IBM i: Local development and deploy")
U["cfi_actions"] = ("https://codefori.github.io/docs/developing/local/actions/", "Code for IBM i: Local actions")
U["cfi_compile"] = ("https://codefori.github.io/docs/developing/editing-compiling/", "Code for IBM i: Editing and compiling")
U["cfi_terminals"] = ("https://codefori.github.io/docs/tips/terminals/", "Code for IBM i: Terminals (PASE and 5250)")
U["cl_crtbndcl"] = (CLDOC + "crtbndcl.htm", "IBM i 7.4 CL: CRTBNDCL")
U["cl_crtlib"] = (CLDOC + "crtlib.htm", "IBM i 7.4 CL: CRTLIB")
U["cl_call"] = (CLDOC + "call.htm", "IBM i 7.4 CL: CALL")
U["cl_callsubr"] = (CLDOC + "callsubr.htm", "IBM i 7.4 CL: CALLSUBR")
U["cl_chgvar"] = (CLDOC + "chgvar.htm", "IBM i 7.4 CL: CHGVAR")
U["cl_sndpgmmsg"] = (CLDOC + "sndpgmmsg.htm", "IBM i 7.4 CL: SNDPGMMSG")

# Added 2026-12-11: the tool server of Lab 2 runs on Render
U["repo_server"] = ("https://github.com/hagsmand/bob-pp4i-tmg/blob/main/mcp-server/server.js", "Code of the tool server (mcp-server/server.js, public)")
U["render_free"] = ("https://render.com/docs/free", "Render: Free instances")
U["render_blueprint"] = ("https://render.com/docs/infrastructure-as-code", "Render: Blueprints (render.yaml)")
U["render_spec"] = ("https://render.com/docs/blueprint-spec", "Render: Blueprint specification")
U["render_web"] = ("https://render.com/docs/web-services", "Render: Web services")
U["render_node"] = ("https://render.com/docs/node-version", "Render: Node.js version")
U["render_regions"] = ("https://render.com/docs/regions", "Render: Regions")
U["render_dashboard"] = ("https://dashboard.render.com/", "Render dashboard")

# Added 2026-12-10 for Lab 3 (move to Node.js and React)
U["vite"] = ("https://vite.dev/guide/", "Vite: Getting started")
U["node_test"] = ("https://nodejs.org/api/test.html", "Node.js: Test runner")
U["react_learn"] = ("https://react.dev/learn", "React: Quick Start")
