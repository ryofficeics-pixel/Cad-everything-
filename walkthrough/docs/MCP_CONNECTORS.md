# MCP / connector decisions
| Tool | Decision | Why |
|---|---|---|
| Blender MCP (bpy-dev, dcc-mcp) | Not installed | `bpy` module drives Blender directly, headless, deterministic, no socket/addon attack surface. Reconsider only for interactive GUI editing. (Repos not audited here: insufficient data.) |
| Higgsfield | CLI (Claude Code) | Installed; MCP is for chat only. Not authenticated. |
| Poly Haven | Later | CC0 textures/HDRIs; prototype uses procedural materials/sky (no download, no licence risk). |
| Sketchfab | Later | Per-asset licence check mandatory. |
| Hunyuan3D/Tripo3D | Not needed | Furniture only; none in PDF. |
| OSM | Not needed | No site coordinates in PDF. |
| GitHub | In use via git | — |
