"""Build the Withings WBS01 replacement battery door.

Run with FreeCAD's Python:  freecad.cmd battery_door.py

Writes wbs01-battery-door.step and wbs01-battery-door.stl next to this script.

Coordinates, in mm: X runs across the door, Y runs up the scale (Y=0 is the
door's bottom edge), and Z=0 is the outer face, which sits on the print bed.
The latch hooks and the tongue rise from the battery-facing side at Z=PLATE_T.
"""
import os

import FreeCAD as App
import MeshPart
import Part

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "wbs01-battery-door"

# --- Plate -------------------------------------------------------------------
PLATE_W = 83.4   # recess is 84.0 wide (measured); 0.3 clearance per side
PLATE_H = 76.5   # recess height minus the slide travel and clearance
PLATE_T = 1.8    # recess is 1.5-2.0 deep (measured)
CORNER_R = 9.35  # bottom corners only; the top corners are square

# --- Latch hooks (T-section, slide in the side keyhole slots) ----------------
HOOK_X = 2.95    # hook centerline, in from each side edge
HOOK_Y = 46.65   # hook center, up from the door's bottom edge
HOOK_L = 7.0     # along the slide direction
STEM_W = 1.8     # narrow slot is ~2.4 wide
STEM_H = 1.5     # ledge wall is ~1.5 thick (measured); the flare catches ~0.3 higher
FOOT_W = 4.2     # wide opening is ~5.5 wide
FOOT_T = 0.8     # flat part of the foot
FLARE = (FOOT_W - STEM_W) / 2  # 45 degree underside, prints without support

# --- Bottom tongue (rides in the center channel, tucks under the rim) --------
TONGUE_W = 5.1   # channel is ~5.5 wide
TONGUE_D = 1.8   # channel is 2.0 deep below the door seat (measured)
TONGUE_IN = 4.5  # length under the plate
TONGUE_OUT = 1.6 # protrusion past the plate's bottom edge

EMBED = 0.2  # how far each feature sinks into the plate so the solids fuse


def prism(points, direction, length):
    """Extrude a closed profile, centered along the extrusion direction."""
    wire = Part.makePolygon([App.Vector(*p) for p in points + [points[0]]])
    solid = Part.Face(wire).extrude(App.Vector(*[c * length for c in direction]))
    solid.translate(App.Vector(*[-c * length / 2 for c in direction]))
    return solid


def plate():
    box = Part.makeBox(PLATE_W, PLATE_H, PLATE_T)
    corners = [
        e for e in box.Edges
        if abs(e.Length - PLATE_T) < 1e-6
        and all(abs(v.Point.y) < 1e-6 for v in e.Vertexes)
    ]
    assert len(corners) == 2
    return box.makeFillet(CORNER_R, corners)


def hook(x):
    """Hook profile in XZ, extruded along Y."""
    s, f = STEM_W / 2, FOOT_W / 2
    z0 = PLATE_T - EMBED
    z1 = PLATE_T + STEM_H
    z2 = z1 + FLARE
    z3 = z2 + FOOT_T
    solid = prism(
        [(-s, 0, z0), (s, 0, z0), (s, 0, z1), (f, 0, z2), (f, 0, z3),
         (-f, 0, z3), (-f, 0, z2), (-s, 0, z1)],
        (0, 1, 0), HOOK_L,
    )
    solid.translate(App.Vector(x, HOOK_Y, 0))
    return solid


def tongue():
    """Tongue profile in YZ, extruded along X; its tip points down the scale."""
    z0 = PLATE_T - EMBED
    solid = prism(
        [(0, TONGUE_IN, z0), (0, 0, z0), (0, 0, PLATE_T),
         (0, -TONGUE_OUT, PLATE_T + TONGUE_OUT),
         (0, -TONGUE_OUT, PLATE_T + TONGUE_D), (0, TONGUE_IN, PLATE_T + TONGUE_D)],
        (1, 0, 0), TONGUE_W,
    )
    solid.translate(App.Vector(PLATE_W / 2, 0, 0))
    return solid


door = plate().fuse([hook(HOOK_X), hook(PLATE_W - HOOK_X), tongue()]).removeSplitter()
assert door.isValid() and len(door.Solids) == 1, "door did not fuse into one solid"

door.exportStep(os.path.join(HERE, NAME + ".step"))
mesh = MeshPart.meshFromShape(Shape=door, LinearDeflection=0.01, AngularDeflection=0.1)
assert mesh.isSolid() and not mesh.hasNonManifolds(), "mesh is not watertight"
mesh.write(os.path.join(HERE, NAME + ".stl"))

b = door.BoundBox
print("door: %.2f x %.2f x %.2f mm, volume %.1f mm^3, %d facets" % (
    b.XLength, b.YLength, b.ZLength, door.Volume, mesh.CountFacets))
