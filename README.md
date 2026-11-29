# Withings WBS01 battery door

A 3D-printable replacement battery cover for the Withings WBS01 connected body scale.

![Rendering of the battery-facing side of the door, showing the two side latch hooks and the bottom tongue](render.png)

> **Status: untested.** The model is built from ruler photos and a few caliper measurements. It has
> not been test-fitted yet, so expect to tune a dimension or two.

This is an unofficial replacement part and is not affiliated with or endorsed by Withings.

## Files

| File | What it is |
|---|---|
| `wbs01-battery-door.stl` | Print-ready mesh, already oriented for printing |
| `wbs01-battery-door.step` | The same part as a solid, for editing in CAD |
| `battery_door.py` | Source: a FreeCAD script that builds the door and writes both files |
| `render.py` | FreeCAD script that renders the STEP file to `render.png` |

## Design

The door is a flat plate with three features on the battery-facing side:

- **Two side latch hooks.** T-section hooks drop into the wide part of the keyhole slots on either
  side of the battery bay, then slide under the narrow part.
- **One bottom tongue.** It rides in the channel at the bottom center of the recess and tucks under
  the rim.

To fit the door, hold it against the scale aligned with the top of the recess, then slide it down
about 6.6 mm until it stops. Once latched, a gap of that size remains at the top of the recess.
Friction is the only thing that keeps the door from sliding back up.

### Dimensions

| Dimension | Value | Source |
|---|---|---|
| Recess width | 84 mm | Measured |
| Recess depth | 1.5–2 mm | Measured |
| Bottom channel depth below the door seat | 2 mm | Measured |
| Ledge wall thickness at the side slots | ~1.5 mm | Measured |
| Plate | 83.4 × 76.5 × 1.8 mm, 9.35 mm bottom corner radius | Derived |
| Hook stem | 1.8 mm wide, 1.5 mm tall, 7 mm long | Derived |
| Hook foot | 4.2 mm wide, reaches 3.5 mm below the door seat | Derived |
| Tongue | 5.1 mm wide, 1.8 mm deep, protrudes 1.6 mm past the plate edge | Derived |

The recess height, the corner radius, and the positions of the slots and channel are scaled from
photos, so they are good to roughly ±0.5 mm. The free depth inside the side slots (the hooks need
3.5 mm) is unconfirmed.

## Printing

Print the STL as exported: outer face on the bed, hooks pointing up. The undersides of the hooks and
the tongue are 45° slopes, so no supports are needed.

## Modifying

Every dimension is a constant at the top of `battery_door.py`. Edit the ones you need, then rebuild
both output files with FreeCAD's command-line Python:

```sh
freecad.cmd battery_door.py
```

The script checks that the result is a single valid solid and a watertight mesh before writing.

To refresh the rendering above, run `render.py` in the FreeCAD GUI. It needs a display; a virtual
one works:

```sh
xvfb-run -a freecad render.py
```

### Tuning the fit

- **Door won't sit flat:** the tongue is too deep (`TONGUE_D`) or the hook stems are too short
  (`STEM_H`).
- **Door rattles outward:** lower `STEM_H` by 0.1–0.2 mm.
- **Door is not flush with the scale:** change `PLATE_T`.
- **Hooks miss the slots:** move them with `HOOK_X` and `HOOK_Y`.

## License

[MIT](LICENSE). It covers the script and the exported models.
