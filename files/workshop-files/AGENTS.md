# Rules for Bob in this practice project

This folder is a practice project for a workshop. The program is PARKFEE, the car park fee program of Demo Mall.

- The old RPG program is `rpg/parkfee.rpgle`. Never change it.
- Change only what I ask. Show me a diff before you save.
- New code goes in `api/` (a Node.js service, no packages) and `web/` (a React page, built with Vite).
  Write documents in `docs/`.
- The official tariff is in the MCP server `mall-tariff` (a web address, set in `.bob/mcp.json`). If a program, a document and the tariff disagree,
  tell me. The tariff is right.
- Write tests with the Node.js test runner (`node:test`). Get every wanted value from the tool `official_fee`.
  Never guess a wanted value.
- Do not install a package that I did not ask for.
- To build the old program on the IBM i, use the project actions in `.vscode/actions.json`.
  Compile only into my current library. The IBM i system is IBM i 7.4.
- Never delete or replace an object that you did not create in this task.
- Use simple names, short comments and simple English.
- If you are not sure, ask a question. Do not guess.
