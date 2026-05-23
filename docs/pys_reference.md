# FL Studio Piano Roll Scripting (.pys) Reference

## Module: fl_score
The primary module for interacting with the Piano Roll.

### Note Object
Properties:
- `number`: MIDI note number (0-127).
- `time`: Start time in ticks (usually 96 ticks per beat / 480 per bar if 120bpm).
- `length`: Duration in ticks.
- `velocity`: Velocity (0.0 to 1.0).
- `pan`: Panning (0.0 to 1.0, 0.5 center).
- `color`: Note color/MIDI channel (0-15).
- `selected`: Boolean.

### Functions
- `score.noteCount`: Returns the number of notes in the score.
- `score.getNote(index)`: Returns a note object.
- `score.addNote(note)`: Adds a note to the score.
- `score.clear(selectedOnly=False)`: Clears the score.

## Script Metadata
Optional but recommended at the top of the file:
```python
# name=Hardtekk Generator
# author=Jules AI
# description=Generates a heavy kick pattern
```

## Typical Workflow
1. Script is triggered via Piano Roll menu.
2. Script modifies the existing score or generates a new one.
