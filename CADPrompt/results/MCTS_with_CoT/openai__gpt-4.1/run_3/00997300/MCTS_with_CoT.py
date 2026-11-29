import cadquery as cq
import math
base_diameter = 1.5
base_height = 0.375
result = cq.Workplane("XY").circle(base_diameter / 2).extrude(base_height)
center_hole_diameter = 0.1875
result = result.faces("<Z").workplane().hole(center_hole_diameter)
peripheral_hole_diameter = 0.1125
peripheral_hole_radius = 0.24375
angles = [0, 120, 240]
for angle in angles:
    x = peripheral_hole_radius * math.cos(math.radians(angle))
    y = peripheral_hole_radius * math.sin(math.radians(angle))
    result = result.faces("<Z").workplane().center(x, y).hole(peripheral_hole_diameter)
result.val().exportStl("MCTS_with_CoT.stl")