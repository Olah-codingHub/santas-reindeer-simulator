# Santa's Reindeer Simulator — Representative Artwork Specification

**Status:** Agreed initial specification  
**Scope:** Static, text-based representative artwork for the nine-reindeer roster.

## 1. Purpose

Each reindeer has an individual, recognisable illustration displayed as part of its terminal profile. These illustrations are representative artwork, not cards, and must be printable directly by Python as text.

The artwork is presentation data. It must not contain or duplicate gameplay statistics, personality values, abilities, condition, progression, or other state stored by the `Reindeer` model.

## 2. Agreed visual standards

| Property | Standard |
|---|---|
| Rendering | Monochrome ASCII only |
| Character set | Printable 7-bit ASCII characters (space through `~`) |
| Target width | 120 columns |
| Target height | Approximately 80 lines |
| Background | Transparent: spaces reveal the terminal's existing background; no background colour is painted |
| Colour and terminal control | No ANSI colour, cursor, or styling escape sequences in artwork assets |
| Font | Monospaced terminal font |
| Orientation | Portrait character composition |
| Style | Detailed, shaded character illustration with a consistent visual language |

The dimensions are targets, not a reason to distort or crop important identifying features. Any intentional exception must be documented and validated.

## 3. Character design requirements

Every illustration must:

- Depict the reindeer as the main subject, not as a card or information panel.
- Be recognisable by its silhouette and at least two deliberate distinguishing visual features.
- Use antlers, head shape, facial expression, posture, proportions, markings, or accessories to distinguish the character.
- Use surrounding scenery only where it supports the composition and does not obscure the reindeer.
- Use the same overall level of detail and visual treatment as the rest of the roster.
- Remain legible when printed in a monospaced terminal.

Initial visual identity concepts (subject to art-direction refinement):

| Reindeer | Suggested distinguishing features |
|---|---|
| Dasher | Lean build and forward-driving sprint posture |
| Dancer | Balanced, graceful stance and elegant antlers |
| Prancer | Proud raised head and expressive pose |
| Vixen | Alert expression and sharper facial silhouette |
| Comet | Larger, powerful build and broad antlers |
| Cupid | Gentle expression and softer visual details |
| Donner | Broad shoulders, sturdy legs and substantial antlers |
| Blitzen | Dynamic pose and sharply branching antlers |
| Rudolph | Clearly visible round nose as the primary identifying feature |

These are visual design prompts, not gameplay rules or final character canon.

## 4. Asset format and location

Store each finished illustration as a UTF-8 plain-text file containing ASCII characters only:

```text
data/
└── artwork/
    └── reindeer/
        ├── dasher.txt
        ├── dancer.txt
        ├── prancer.txt
        ├── vixen.txt
        ├── comet.txt
        ├── cupid.txt
        ├── donner.txt
        ├── blitzen.txt
        └── rudolph.txt
```

The asset files contain only the artwork. Do not embed Python code, gameplay data, card headings, statistics, ability descriptions, or ANSI escape sequences in them.

Use LF (`\n`) line endings. Trailing spaces are not required in stored files; the renderer may pad lines to the target width when needed.

## 5. Production workflow

Artwork creation is an offline development activity:

1. Agree the character's visual identity and reference composition.
2. Convert or construct the reference as a character grid using a controlled luminance-to-character ramp.
3. Refine the silhouette and important features manually. Automated conversion alone is not considered finished artwork.
4. Fit the composition to the target dimensions without distorting its proportions.
5. Save the final monochrome ASCII asset as a plain-text file.
6. Run asset validation and inspect it in a monospaced terminal.

The running game must not need source images, image-processing libraries, network access, or an image-conversion step to display an illustration.

## 6. Runtime architecture

Keep artwork loading and presentation in the interface layer. The `Reindeer` model remains the single source of truth for gameplay state.

Proposed responsibilities:

- `data/artwork/reindeer/*.txt`: artwork assets only.
- `interface/artwork_display.py`: locate, load, validate, and print one reindeer's artwork.
- `interface/profile_display.py`: compose representative artwork with the live reindeer profile data.
- `tests/test_artwork.py`: validate the asset collection and artwork loader.

The renderer should accept a reindeer identifier or name and resolve it to the corresponding asset. It should not contain nine separate hardcoded rendering functions.

Missing or unreadable artwork must produce a clear, controlled error or documented fallback. It must not crash unrelated game systems.

## 7. Validation and acceptance criteria

An artwork asset is accepted when:

- The file exists and is readable as UTF-8.
- It is non-empty and contains visible, non-whitespace artwork.
- Every non-newline character is printable 7-bit ASCII.
- It contains no ANSI escape sequences or other terminal control characters.
- It does not exceed 120 columns or approximately 80 lines unless an exception is documented.
- It uses no painted background; blank spaces remain ordinary spaces.
- Its composition has been visually inspected in a monospaced terminal.
- Its identifying features are distinguishable from the other roster illustrations.

The artwork subsystem is accepted when all nine roster names resolve to valid assets, the loader handles unknown names and missing files predictably, and tests can run without starting the interactive game.

## 8. Incremental implementation plan

1. **Specification:** agree and record these standards.
2. **Rudolph reference asset:** rebuild Rudolph to this specification and use it to refine the production standard.
3. **Artwork loader and renderer:** implement one reusable loader/display function.
4. **Automated validation:** add tests for file format, dimensions, roster coverage, and error handling.
5. **Remaining eight assets:** create each using the same workflow and validate it.
6. **Profile integration:** display artwork alongside the existing reindeer profile without duplicating model data.

Do not create all nine illustrations before the Rudolph reference asset and reusable display mechanism have been reviewed.

## 9. Compatibility note

The previously generated Rudolph files are not compliant with this specification: they use ANSI colour sequences and the plain-text version is 180 columns by 90 lines. Treat them as visual experiments only. Do not integrate them as final project assets. Rebuild or convert Rudolph as the first compliant reference asset.
