import cadquery as cq

# Parameters
outer_diameter = 0.078575
inner_diameter = 0.058318
height = 0.75
semi_cut_diameter = 0.078654

# Step 1: Create hollow cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Step 2: Sketch semi-circular profile at midpoint of cylinder (for cutting)
# The semi-circle is in the XZ plane, centered at (0, height/2, 0)

cut_extrude_length = outer_diameter * 2  # large enough to cut through

cut_solid = (
    cq.Workplane("XZ")
    .workplane(offset=height / 2)
    .moveTo(-semi_cut_diameter / 2, 0)
    .threePointArc((0, semi_cut_diameter / 2), (semi_cut_diameter / 2, 0))
    .lineTo(semi_cut_diameter / 2, -height)
    .lineTo(-semi_cut_diameter / 2, -height)
    .close()
    .extrude(cut_extrude_length, both=True)
)

# Subtract the semi-circular cut from the cylinder
result = cylinder.cut(cut_solid)

# Export as STL
result.val().exportStl("MCTS.stl")