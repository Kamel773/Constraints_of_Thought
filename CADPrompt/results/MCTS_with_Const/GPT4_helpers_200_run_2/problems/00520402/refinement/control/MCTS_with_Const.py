import cadquery as cq
outer_dia = 0.078575
inner_dia = 0.058318
height = 0.75
semi_cut_dia = 0.078654
semi_radius = semi_cut_dia / 2
# Step 1: Create hollow cylinder
result = cq.Workplane("XY").circle(outer_dia/2).circle(inner_dia/2).extrude(height)
# Step 2: Create semi-circular cut (semi-cylinder)
# Create a full cylinder
semi_cyl = cq.Workplane("XY").circle(semi_radius).extrude(height)
# Intersect with a box to keep only the positive-X half (semi-cylinder)
box = cq.Workplane("XY").box(semi_cut_dia, semi_cut_dia*2, height, centered=[False, True, False]).translate((0, 0, 0))
semi_cylinder = semi_cyl.intersect(box)
# Step 3: Position the semi-cylinder so its flat face is aligned with X=0, and center it on the main cylinder
# Since the box is not centered in X, the flat face is at X=0, so the semicircle is from X=0 to X=+semi_radius
# Center the semi-cylinder on Y, Z, and align X=0 to X=0 of cylinder
# Optionally, rotate if a different orientation is needed; the request did not specify so leave as is
result = result.cut(semi_cylinder)
result.val().exportStl("MCTS_with_Const.stl")
