# Wormhole for AI coding agents

Wormhole ships two files written for AI coding agents (Claude Code, Codex, Cursor, Copilot and the like), so an
agent working in your project can wire a character controller to portals without guessing the API.

| File | In the package | Download |
|---|---|---|
| **AGENTS.md**: the step-by-step recipe for connecting any character controller (the same content as [Connecting any character controller](character-controller.md)) | `Packages/com.unknownpixel.wormhole/Documentation~/AGENTS.md` | [AGENTS.md](https://raw.githubusercontent.com/Unknown-Pixel-Studio/Wormhole-docs/main/agents/AGENTS.md) |
| **Agent skill** `wormhole-character-controller`: the same recipe as a skill, which the agent loads on its own when you ask it to wire a controller or when a crossing misbehaves | `Packages/com.unknownpixel.wormhole/Documentation~/AgentSkills/wormhole-character-controller/SKILL.md` | [SKILL.md](https://raw.githubusercontent.com/Unknown-Pixel-Studio/Wormhole-docs/main/agents/skills/wormhole-character-controller/SKILL.md) |

## Using them

- **AGENTS.md**: most agents read an `AGENTS.md` at the root of the repository. Copy the file there, or merge its
  content into the `AGENTS.md` / `CLAUDE.md` you already have. You can also point the agent at the copy inside the
  package: *"Follow Packages/com.unknownpixel.wormhole/Documentation~/AGENTS.md to connect my player."*
- **Skill** (Claude Code and other agents that read skills): copy the `wormhole-character-controller` folder to
  `.claude/skills/` at the root of your project. The agent then picks it up when the task matches.

Both files name only types, fields and methods that exist in the shipped package. The recipe ends with a
compile-checked example, `Documentation~/Examples/CustomControllerPortalTraveller`: a minimal first-person
controller that caches its own yaw and velocity, and the adapter that carries both through a portal.

!!! note
    The links inside AGENTS.md (`../Runtime/...`) are relative to its place in the package; they resolve when the
    file is read from there.
