# Parallel Agent Swarm Strategy

A high-speed, high-risk approach to implementing complex projects using multiple Qwen agents in parallel. Minimizes wall-clock time at the cost of higher token usage and coordination complexity.

---

## Core Concept

Launch multiple agents simultaneously, each owning specific files/phases of a project. Agents work independently based on pre-defined contracts, then results are merged, tested, and conflicts resolved.

---

## When to Use

**Good for:**
- Large projects with clear component boundaries
- Speed is priority over token cost
- Components have minimal interdependencies
- You can tolerate and resolve merge conflicts

**Bad for:**
- Tightly coupled systems requiring iterative discovery
- Token-constrained workflows
- Projects where correctness > speed
- When you don't have time to resolve conflicts

---

## Agent Count Trade-offs

| Agents | Speed | Risk | Coordination | Best For |
|--------|-------|------|--------------|----------|
| 1 | Slowest | Lowest | Trivial | Small projects, token savings |
| 2-4 | Fast | Medium | Moderate | Medium projects, balanced approach |
| 8 | Fastest | High | Complex | Large projects, maximum speed |
| 12+ | Diminishing returns | Very High | Near chaos | Not recommended |

**Sweet spot: 8 agents** with strict file ownership.

---

## Step-by-Step Workflow

### Step 1: Define Contracts

Before launching any agent, pre-define all interfaces between components. This is critical—agents depend on these contracts to work independently.

**Define:**
- **Database Models:** Table names, columns, relationships, field types
- **API Endpoints:** Route paths, HTTP methods, request/response JSON schemas
- **WebSocket Protocol:** Message types, payload structures, event names
- **UI Contracts:** Template variable names, CSS class names, JavaScript event names
- **Shared Constants:** Enum values, config keys, magic strings

Save contracts in a `CONTRACTS.md` file that all agents reference.

---

### Step 2: Assign File Ownership

Each agent owns specific files/folders. **Zero overlap = zero conflicts.**

Example assignment:

| Agent | Responsibility | Owns |
|-------|---------------|------|
| 1 | Setup + Models | `main.py`, `config.py`, `database.py`, `models/*.py`, `requirements.txt` |
| 2 | API + Services | `routers/api.py`, `services/*.py` |
| 3 | WebSocket | `routers/websocket.py`, `services/websocket_service.py` |
| 4 | Desktop GUI | `gui.py`, `gui_components/*.py` |
| 5 | Web Templates | `templates/*.html` |
| 6 | Static Assets | `static/css/*.css`, `static/js/*.js` |
| 7 | Content Features | `routers/views.py`, additional services |
| 8 | Tests | `tests/test_*.py`, `test_playwright.py`, test configs |

**Rule:** If a file isn't in your ownership list, you CANNOT edit it.

---

### Step 3: Create Project Skeleton

Create empty directory structure + placeholder files so agents have clear targets and import paths work:

```
project/
├── main.py
├── config.py
├── database.py
├── gui.py
├── requirements.txt
├── models/
│   └── __init__.py
├── routers/
│   └── __init__.py
├── services/
│   └── __init__.py
├── templates/
├── static/
│   ├── css/
│   └── js/
└── tests/
```

Create empty `__init__.py` files so Python packages are recognized.

---

### Step 4: Launch Agents in Parallel

Launch all agents in a single message with multiple agent tool calls. Each agent gets:

1. **Role & goal** - What they're building
2. **File ownership** - Exact files they can edit (and cannot touch)
3. **Contracts** - API endpoints, model definitions, protocols
4. **Dependencies** - What they import from other agents (with contract refs)
5. **Code style** - Conventions, patterns, naming
6. **Deliverables** - Specific checklist of what success looks like

---

### Step 5: Collect Results + Update Worklog

After all agents return, log everything in `worklog.md`:

```markdown
# Worklog - [Project Name]

## Session: [Date] - Parallel Agent Swarm

### Agent 1: [Name]
- Started: HH:MM
- Completed: HH:MM
- Files created: [list]
- Errors encountered: [list]
- Notes: [any issues or decisions]
- Status: ✅ / ❌

[Repeat for all agents]
```

---

### Step 6: Detect + Resolve Conflicts

Even with strict ownership, check for:

- **Import conflicts** - Multiple agents editing `__init__.py` files
- **Duplicate definitions** - Same function/class defined differently
- **Route collisions** - Same endpoint path in different routers
- **CSS clashes** - Same class names with different styles
- **Protocol mismatch** - WebSocket message format inconsistencies
- **Model conflicts** - Different field names for same concept

If conflicts exist, spawn a **merge agent** with:
- List of conflicting files
- Current versions
- Contract definitions
- Clear reconciliation instructions

---

### Step 7: Run Tests

Execute full test suite:

```bash
# Unit + integration tests
pytest

# E2E browser tests (if applicable)
playwright test
```

If tests fail:
1. Analyze failure output
2. Identify root cause (which agent/component)
3. Spawn fix agent for specific files
4. Re-run tests

---

### Step 8: Final Verification

- Manual visual checks of UIs
- Integration testing across components
- Verify all deliverables from plan
- Documentation review
- Performance profiling if needed

---

## Agent Prompt Template

Use this structure for each agent launch:

```
You are implementing [COMPONENT NAME] for [PROJECT].

## Your Role
[1-2 sentence description of what you're building]

## Files You Own (ONLY edit these)
- path/to/file1.py
- path/to/file2.py

## Files You CANNOT Touch
- [List files outside your ownership]

## Contracts to Implement
[Exact specifications: endpoints, models, protocols, etc.]

## Dependencies
[What other components you depend on + contract references]

## Code Style
- [Conventions, naming, patterns]
- [No comments unless explicitly asked]
- [Follow existing project patterns]

## Deliverables
- [ ] Specific checklist of what to implement
- [ ] What success looks like

## Important Rules
- If you need to import from another agent's file, use the contract definitions
- Do NOT create placeholder or TODO code - implement fully
- Report any conflicts or ambiguities immediately
- If a contract is unclear, make a reasonable assumption and document it
```

---

## Conflict Resolution Strategy

| Conflict Type | Resolution |
|--------------|-----------|
| Import conflicts in `__init__.py` | Merge all exports into unified init |
| Route collisions | Rename or consolidate endpoints |
| CSS clashes | Apply BEM naming or namespace by component |
| Protocol mismatch | Pick one format, update all references |
| Model field conflicts | Use contract definition as source of truth |
| Service overlap | Merge services or clarify boundaries |

Spawn a dedicated merge agent to handle conflicts. Give them:
- The conflicting file(s)
- All versions that need reconciling
- Contract definitions
- Instruction: "Merge these without breaking functionality"

---

## Risk Mitigation

| Risk | Mitigation |
|------|-----------|
| Agents block each other | Pre-define contracts thoroughly before launch |
| File overlap | Strict ownership rules, no shared files |
| Import errors | Clear import paths in contracts |
| Protocol mismatch | Exact message formats specified upfront |
| Test failures | Comprehensive test suite catches issues |
| Total failure | Use version control, easy to rollback |
| Agent hallucination | Specify exact code patterns to follow |

---

## Worklog Tracking

Always maintain a `worklog.md` with:
- Session timestamps
- Agent names and responsibilities
- Files created/modified per agent
- Errors and resolutions
- Final status per agent

This provides:
- Audit trail for debugging
- Reference for future sessions
- Progress tracking
- Accountability

---

## Scaling to Other Projects

This strategy is project-agnostic. To reuse on any project:

1. **Adapt agent count** - Match project complexity (4 for small, 8 for large)
2. **Define new contracts** - Models, APIs, UI specific to your project
3. **Adjust file ownership** - Map to your project's directory structure
4. **Customize test strategy** - Unit, integration, E2E as appropriate
5. **Use worklog.md** - Track everything for debugging and reference

Works for:
- Web applications (frontend + backend)
- CLI tools
- API services
- Desktop apps with web components
- Full-stack projects
- Mobile apps (shared code generation)
- Documentation sites
- Data pipelines

---

## Pro Tips

- **Contracts are king** - Spend extra time here, saves hours of conflict resolution
- **Over-specify, don't under-specify** - Better too much detail in prompts
- **Test immediately** - Don't wait, run tests the moment agents return
- **Keep git history** - Commit before swarm, commit after, easy to diff
- **Have a fallback** - If swarm fails completely, fall back to sequential agents
- **Learn from conflicts** - Pattern matches between sessions? Fix your process
- **Not every project needs this** - Use judgement, this is a tool not a rule

---

## Quick Reference Checklist

Before launching a swarm:

- [ ] Contracts defined and documented in `CONTRACTS.md`
- [ ] File ownership assigned (zero overlap)
- [ ] Project skeleton created with `__init__.py` files
- [ ] Agent prompts written using template
- [ ] `worklog.md` created and ready
- [ ] Test suite scaffolded
- [ ] Merge strategy prepared
- [ ] Version control committed (rollback point)

After agents return:

- [ ] All agent outputs logged in `worklog.md`
- [ ] Conflicts detected and resolved
- [ ] Tests run and passing
- [ ] Manual verification done
- [ ] Final commit made with descriptive message

---

## Example: Easy Presenter Swarm

**Project:** Presentation app (EasyWorship/ProPresenter alternative)
**Agents:** 8
**Stack:** Python FastAPI + CustomTkinter + Web UI

| Agent | Task | Key Files |
|-------|------|-----------|
| 1 | Project setup + database models | `main.py`, `models/*.py`, `database.py` |
| 2 | REST API + business logic | `routers/api.py`, `services/*.py` |
| 3 | WebSocket real-time sync | `routers/websocket.py` |
| 4 | CustomTkinter local GUI | `gui.py` |
| 5 | Web templates (remote, OBS, stage) | `templates/*.html` |
| 6 | Static CSS + JS + themes | `static/**/*.{css,js}` |
| 7 | Content features (songs, Bible, schedules) | Additional services + views |
| 8 | Automated tests | `tests/**/*.py` |

---

**Use this document as a template for any project. Copy it, adapt the agents, define your contracts, and swarm.**
