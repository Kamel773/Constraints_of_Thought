import cadquery as cq

# Dimensions
outer_diameter = 0.702675
wall_thickness = 0.049281
inner_diameter = outer_diameter - 2 * wall_thickness  # = 0.604113
width = 0.75

# 1. Create hollow cylinder
pipe = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .circle(inner_diameter/2)
    .extrude(width)
)

# 2. Create box for removing sector
# The box's size is the same as the outer diameter in both X and Y, and same width as pipe
# We'll place the box so it overlaps the cylinder's side
box_size = outer_diameter
box_width = width

# To remove a sector from the cylinder, we'll align the box so its one face is tangent to the cylinder's center (along X axis)
# Place box so that its minX face is at x = 0 (center of cylinder), and the rest of the box projects outwards
box = (
    cq.Workplane("XY")
    .box(box_size, box_size, box_width, centered=(False, True, False))
    .translate((0, 0, width/2))
)

# 3. Cut the box from the hollow cylinder
result = pipe.cut(box)

# Export
result.val().exportStl("MCTS.stl")