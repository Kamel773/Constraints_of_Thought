import cadquery as cq

# Dimensions
outer_diameter = 0.702675
wall_thickness = 0.049281
width = 0.75
inner_diameter = outer_diameter - 2 * wall_thickness

# Step 1: Create hollow cylinder (pipe)
pipe = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(width)
)

# Step 2: Create box for cutting a sector
box_size = outer_diameter
box_width = width
# The box needs to intersect the cylinder to remove a sector
# Place it so that it removes roughly 1/4 of the pipe (for a visible sector removal)
# We'll place the box so its one face is tangent to the center of the pipe (X=0), extending in +X
box = (
    cq.Workplane("XY")
    .box(box_size, box_size, box_width, combine=False)
    .translate((box_size / 2, 0, width / 2))
)

# Step 3: Subtract the box from the cylinder
open_pipe = pipe.cut(box)

open_pipe.val().exportStl("MCTS_with_CoT.stl")