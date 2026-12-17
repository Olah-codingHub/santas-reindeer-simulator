# Project Context: Santa's Reindeer Simulator

This file is the source of truth for future development conversations about this project. Read it before proposing code changes. Keep it updated when important design decisions change.

## 1. Project identity

**Name:** Santa's Reindeer Simulator  
**Language:** Python  
**Initial interface:** Interactive terminal application  
**Project style:** Hybrid management simulator, character simulation and competition game  
**Intended complexity:** Advanced beginner/intermediate-to-advanced Python, with an emphasis on object-oriented programming, modular design, testing and persistence.

The player acts as Santa's Head Reindeer Trainer. They manage the nine traditional reindeer, develop their attributes through training, respond to random events, enter competitions and prepare a team for a Christmas Eve flight.

The reindeer must feel like individual characters, not just rows of statistics. Their attributes, personalities, condition, abilities and relationships should influence outcomes.

## 2. Core design principles

1. **Modular architecture:** Keep models, simulation systems, managers and interface code separate.
2. **One shared source of truth:** Each reindeer should be represented by one persistent object/state record. Systems must update that shared state rather than keeping conflicting copies.
3. **Separation of concerns:** The `Reindeer` model stores and validates reindeer state. Systems implement rules such as training and competitions. Managers coordinate collections, persistence and records. The interface handles input and presentation.
4. **Testable mechanics:** Put calculations in functions/methods that can be tested without running the interactive menu.
5. **Reproducible randomness:** Use an injectable or centrally managed random-number generator/seed so tests and bugs can be reproduced.
6. **Readable code:** Prefer clear names, type hints, docstrings and small functions. Avoid overengineering.
7. **No premature feature expansion:** Complete and test the current milestone before adding optional features.

## 3. Main gameplay systems

### Required systems

- Reindeer profiles and roster of nine
- Attributes and personality characteristics
- Unique special abilities
- Training, fatigue and recovery
- XP and levelling
- Random events and player choices
- Multiple competitions and leaderboards
- Christmas Eve flight simulator
- Statistics and historical records
- JSON save/load

### Possible later extensions

- Relationships, friendships and rivalries
- Stable, food and comfort management
- Autonomous personality-driven decisions
- In-game calendar and Christmas countdown
- Ageing, retirement and multiple seasons
- More advanced terminal presentation or a graphical interface

Do not implement optional extensions before the required systems work.

## 4. Reindeer roster

The initial roster consists of:

- Dasher
- Dancer
- Prancer
- Vixen
- Comet
- Cupid
- Donner
- Blitzen
- Rudolph

Each reindeer should have an individual name, identity, attributes, personality, special ability and progression/condition data.

Initial special-ability concepts:

| Reindeer | Ability | Intended theme |
|---|---|---|
| Dasher | Lightning Sprint | Temporary speed boost |
| Dancer | Agile Movement | Reduced agility penalties |
| Prancer | Showmanship | Confidence or morale boost |
| Vixen | Quick Thinking | Problem-solving advantage |
| Comet | Power Surge | Temporary strength boost |
| Cupid | Team Spirit | Improves team cohesion |
| Donner | Iron Endurance | Reduced stamina consumption |
| Blitzen | Thunder Acceleration | Acceleration boost |
| Rudolph | Red Nose Navigation | Better visibility/navigation in poor weather |

These are design concepts, not final balance values. Implement abilities through a flexible mechanism rather than a large collection of hardcoded special cases.

## 5. Suggested attribute model

Keep skill attributes separate from condition attributes.

### Skill attributes (normally 0–100)

- Physical: speed, strength, stamina, agility
- Mental: intelligence, focus, navigation
- Social: teamwork, confidence, morale

### Condition attributes (normally 0–100)

- Health: higher is better
- Fatigue: lower is better
- Happiness: higher is better

### Progression and records

- Level
- Experience points (XP)
- Age
- Flights completed
- Competition wins
- Training sessions completed

Use validation so bounded attributes cannot go below 0 or above 100. Decide carefully whether all skill attributes should be trainable and whether some attributes have individual caps.

Personality should be represented separately from skills. Initial proposed personality dimensions are confidence, discipline and sociability. Personality should influence behaviour and modifiers without replacing the underlying skill attributes.

## 6. Training and progression rules

Initial training concepts:

| Exercise | Main attribute | Secondary attribute |
|---|---|---|
| Sprint training | Speed | Agility |
| Endurance running | Stamina | Strength |
| Strength training | Strength | Stamina |
| Obstacle course | Agility | Focus |
| Navigation drills | Navigation | Intelligence |
| Team exercises | Teamwork | Morale |

Training should:
1. Check whether the reindeer can train.
2. Calculate improvement using base gain, relevant personality modifier and a random factor.
3. Apply diminishing returns at high attribute values.
4. Award XP.
5. Increase fatigue.
6. Check for relevant events or injury rules.

Rest should reduce fatigue and may restore health. Avoid allowing training to produce unlimited gains or negative condition values.

The proposed XP thresholds are provisional:
- Level 1: 0 XP
- Level 2: 100 XP
- Level 3: 250 XP
- Level 4: 450 XP
- Level 5: 700 XP
- Level 6: 1,000 XP

Prefer a configurable progression formula or table over scattering thresholds throughout the code.

## 7. Random events

Events may relate to training, health, social interactions, weather, competitions or special reindeer abilities.

An event should ideally define:
- Identifier and name
- Description
- Category
- Trigger conditions or probability
- Target (individual, pair, team or global)
- Effects
- Optional player choices and consequences

Keep event selection separate from event effects. Validate event effects so they cannot put attributes outside permitted ranges.

## 8. Competition system

Initial competition types:

- Sprint race: speed, acceleration, agility and focus
- Endurance challenge: stamina and fatigue management
- Agility challenge: agility and focus
- Navigation challenge: navigation and intelligence

Use a separate scoring function for each competition. Apply condition, personality, abilities and controlled random variation. Results should be explainable: show the score components or a short performance summary rather than presenting an unexplained random winner.

Competitions should award XP and update individual and historical records. Competition rules should be testable independently of menus.

## 9. Christmas Eve flight simulator

This is the main showcase feature.

The player selects a team (initially allow 3–9 reindeer) and assigns positions in a formation. The traditional nine-reindeer team should be supported.

A flight consists of stages such as:
1. Take-off
2. Initial ascent
3. Long-distance flight
4. Weather encounters
5. Navigation challenges
6. Final descent
7. Mission report

Flight performance should consider:
- Team speed
- Navigation
- Endurance/stamina
- Teamwork
- Formation effectiveness
- Individual fatigue and health
- Weather
- Special abilities
- Random incidents

Weather examples: clear skies, snowfall, blizzard, strong winds and icy conditions. Rudolph's ability may help with visibility in poor weather.

Do not make the entire mission outcome depend on one random roll. Calculate performance across stages, show events as they occur and produce a final report with success, duration/score, individual contributions, fatigue and XP.

## 10. Proposed architecture

Use this as a starting point, not an inflexible requirement:

```text
santas-reindeer-simulator/
├── README.md
├── PROJECT_CONTEXT.md
├── .gitignore
├── requirements.txt
├── main.py
├── models/
│   ├── reindeer.py
│   ├── personality.py
│   ├── ability.py
│   └── relationship.py
├── systems/
│   ├── training.py
│   ├── events.py
│   ├── competitions.py
│   ├── flight_simulator.py
│   ├── weather.py
│   └── progression.py
├── managers/
│   ├── roster_manager.py
│   ├── save_manager.py
│   └── statistics_manager.py
├── interface/
│   ├── menus.py
│   ├── display.py
│   ├── profile_display.py
│   └── ascii_art.py
├── data/
│   ├── reindeer.json
│   └── events.json
└── tests/
    ├── test_reindeer.py
    ├── test_training.py
    ├── test_competitions.py
    └── test_simulator.py
```

Avoid creating empty modules just to fill the structure. Add files when the corresponding milestone begins.

### Responsibilities

- `models/`: Data models and domain behaviour.
- `systems/`: Game rules and simulation calculations.
- `managers/`: Roster coordination, persistence and historical statistics.
- `interface/`: Terminal menus, formatting and ASCII art only.
- `data/`: Initial configuration and save data.
- `tests/`: Automated tests.

## 11. Development roadmap

Work through these milestones in order.

### Milestone 1 — Core foundation
- Create the repository and Python project structure.
- Implement the `Reindeer` model.
- Define the nine initial reindeer.
- Add attribute validation and personality.
- Display an ASCII profile for each reindeer.
- Build a basic main menu.

**Acceptance criteria:** The application starts, displays all nine reindeer, allows a profile to be inspected and rejects invalid attribute values.

### Milestone 2 — Training and progression
- Add training exercises and calculations.
- Add fatigue and recovery.
- Add XP and levelling.
- Add diminishing returns.
- Test boundary conditions.

**Acceptance criteria:** Training changes the correct attributes, awards XP and increases fatigue; resting reduces fatigue; attributes remain within bounds.

### Milestone 3 — Random events
- Add event definitions and selection.
- Add target selection and event effects.
- Add player choices.
- Add weather-related events.

**Acceptance criteria:** Events can be triggered predictably in tests and apply valid, controlled state changes.

### Milestone 4 — Competitions
- Add competition types and scoring.
- Add abilities and modifiers.
- Add results, XP and leaderboards.

**Acceptance criteria:** Competitions produce explainable results, update records and can be tested without the menu.

### Milestone 5 — Flight simulator
- Add team selection and formation.
- Add weather and flight stages.
- Add stage-level calculations and incidents.
- Add final mission report.

**Acceptance criteria:** A flight can be run from preparation to report, with team condition and outcomes updated correctly.

### Milestone 6 — Persistence and statistics
- Save and load reindeer and game state using JSON.
- Track historical competition and flight records.
- Handle missing, invalid or outdated save files safely.

**Acceptance criteria:** Progress survives closing and reopening the application.

### Milestone 7 — Polish and testing
- Improve Rich-based terminal presentation.
- Add progress indicators and controlled animations.
- Expand automated tests.
- Balance mechanics and improve documentation.

**Acceptance criteria:** A complete, documented and robust terminal application.

## 12. Technical choices

- Python standard library for core logic.
- `random.Random` instance or equivalent injected RNG for reproducible tests.
- JSON for initial data and save files.
- `rich` for terminal tables, panels, progress bars and styling.
- `pytest` for automated testing.
- Type hints and docstrings for public classes and functions.

Do not add dependencies without a clear reason. Keep core game logic independent of Rich so it can be tested and potentially reused in a future graphical interface.

## 13. Guidance for future ChatGPT coding sessions

When helping develop this project:

1. Treat this file as the project's design context.
2. First identify the current milestone and the files involved.
3. Explain the purpose of each class/function before introducing substantial code.
4. Prefer incremental implementation over generating the entire application at once.
5. Provide complete, runnable code for the files being created or changed, and clearly identify file paths.
6. Explain how new code connects to existing modules.
7. Include validation and error handling where appropriate.
8. Include tests for important calculations and edge cases.
9. Do not silently change established attribute names, formulas, data structures or architecture. Explain proposed changes and their consequences first.
10. Do not assume code has been run or tested unless it has actually been executed.
11. If existing project files are provided, inspect them before proposing replacements. Preserve working code and avoid overwriting unrelated work.
12. At the end of a coding task, summarise files created/changed, how to run or test them, and the next sensible step.

### Current development status

**Status: Specification complete; implementation not yet started.**

No code implementation or final balancing values have been established yet. Treat all example statistics, formulas and mechanics in this document as provisional until implemented and tested.

**Current next task:** Create the repository, then implement Milestone 1, beginning with `models/reindeer.py` and the initial reindeer data.
