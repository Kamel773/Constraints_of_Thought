import cadquery as cq

# Dimensions
outer_diameter = 0.702675  # units
wall_thickness = 0.049281  # units
inner_diameter = outer_diameter - 2 * wall_thickness  # = 0.604113 units
width = 0.75  # units

# 1. Create hollow cylinder (pipe)
pipe = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(width)
)

# 2. Create box for cutting sector
# The box's height and depth are both equal to the outer diameter.
# The box's width matches the cylinder's width.
box_size = outer_diameter  # height and depth
box_width = width

# Position the box so it removes a sector from the cylinder
# Strategy: Place the box so that it starts at the center and extends outward.
# The box will be centered in Z (same as the pipe extrusion)
# Move the box along X by half its own size (so it starts at the center of the cylinder)
box = (
    cq.Workplane("XY")
    .box(box_size, box_size, box_width, centered=(False, True, False))
    .translate((0, 0, width / 2))
)

# 3. Cut the box from the hollow cylinder
result = pipe.cut(box)

# Export to STL
result.val().exportStl("MCTS.stl")