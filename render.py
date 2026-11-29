"""Render wbs01-battery-door.step to render.png using FreeCAD's 3D view.

Needs the FreeCAD GUI and a display (a virtual one works):

    xvfb-run -a freecad render.py
"""
import os
import time

import FreeCAD as App
import FreeCADGui as Gui
import Part

HERE = os.path.dirname(os.path.abspath(__file__))

doc = App.newDocument("render")
door = doc.addObject("Part::Feature", "Door")
door.Shape = Part.read(os.path.join(HERE, "wbs01-battery-door.step"))
doc.recompute()

door.ViewObject.ShapeColor = (0.93, 0.92, 0.88)
door.ViewObject.LineColor = (0.25, 0.25, 0.25)
door.ViewObject.LineWidth = 1.5
door.ViewObject.DisplayMode = "Flat Lines"

view = Gui.ActiveDocument.ActiveView
view.setAxisCross(False)


def settle(seconds=1.5):
    """Let FreeCAD finish its camera animation before the next step."""
    end = time.time() + seconds
    while time.time() < end:
        Gui.updateGui()
        time.sleep(0.02)


# Low view of the battery-facing side, with the door's bottom edge nearest.
view.setCameraType("Orthographic")
view.setCameraOrientation(App.Rotation(App.Vector(0, 0, 1), 30) * App.Rotation(App.Vector(1, 0, 0), 62))
settle()
view.fitAll()
settle()
view.saveImage(os.path.join(HERE, "render.png"), 1600, 1000, "White")

App.closeDocument(doc.Name)
Gui.getMainWindow().close()
