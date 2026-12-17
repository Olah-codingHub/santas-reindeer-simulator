# Santa's Reindeer Simulator 🦌

An advanced Python terminal-based reindeer management and simulation game.

Take on the role of Santa's Head Reindeer Trainer. Manage the nine reindeer, develop their skills, respond to random events, enter competitions and prepare a team for the Christmas Eve flight.

## Planned features

- Individual reindeer profiles, attributes and personalities
- Training, fatigue, recovery, XP and levelling
- Random events and player decisions
- Sprint, endurance, agility and navigation competitions
- Christmas Eve flight simulator
- Statistics, leaderboards and persistent saves
- ASCII art and a colourful terminal interface

## Project status

**Planning and setup.** The project specification is documented in [`PROJECT_CONTEXT.md`](PROJECT_CONTEXT.md). Implementation will follow its staged roadmap, beginning with the reindeer model and roster.

## Getting started

Python 3.11 or later is recommended.

```bash
git clone <your-repository-url>
cd santas-reindeer-simulator
python -m venv .venv
```

Activate the virtual environment:

**Windows PowerShell**
```powershell
.venv\\Scripts\\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies when they are added:

```bash
pip install -r requirements.txt
```

Run the application once `main.py` has been implemented:

```bash
python main.py
```

## Project structure

The planned architecture separates data models, game systems, managers, terminal interface, data and tests. See `PROJECT_CONTEXT.md` for the full design and development plan.

## Development

Work through the milestones in `PROJECT_CONTEXT.md`. Keep game logic independent from terminal presentation, use reproducible randomness for tests, and add tests as each system is implemented.

## License

No licence has been selected yet. Choose one before accepting external contributions or publishing reusable code.
