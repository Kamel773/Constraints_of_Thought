import cadquery as cq
import math
outer_dia = 0.078575
inner_dia = 0.058318
height = 0.75
semi_cut_dia = 0.078654
semi_radius = semi_cut_dia / 2
# Step 1: Create solid outer cylinder
result = cq.Workplane("XY").circle(outer_dia / 2).extrude(height)
# Step 2: Hollow out the cylinder
result = result.faces("<Z").workplane(centerOption="CenterOfMass").circle(inner_dia / 2).cutThruAll()
# Step 3: Semi-circular cut - create a full cylinder, then intersect with a box to keep half
semi_cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(semi_radius)
    .extrude(height)
)
# Intersect with a large box to keep only the positive-X half (semi-cylinder)
box = cq.Workplane("XY").box(semi_radius * 2, semi_radius * 2, height, centered=[False, True, False]).translate((0, 0, 0))
semi_cylinder = semi_cyl.intersect(box)
# Position the semi-cylinder so its base matches main cylinder's base (Z=0)
# Both are extruded from Z=0 to Z=height, so already aligned
result = result.cut(semi_cylinder)
result.val().exportStl("MCTS_with_Const.stl")