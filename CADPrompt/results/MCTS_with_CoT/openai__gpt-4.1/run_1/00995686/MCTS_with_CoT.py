import cadquery as cq

# Dimensions
outer_d = 0.702675
wall_thickness = 0.049281
inner_d = outer_d - 2 * wall_thickness  # = 0.604113
width = 0.75

# Step 1: Create hollow cylinder (pipe)
pipe = (
    cq.Workplane("XY")
    .circle(outer_d / 2)
    .circle(inner_d / 2)
    .extrude(width)
)

# Step 2: Cut box-shaped section to remove a sector
box_size = outer_d
box = (
    cq.Workplane("XY")
    .box(box_size, box_size, width, combine=False)
    .translate((outer_d / 2, 0, width / 2))
)
pipe_cut = pipe.cut(box)

# Step 3: Fillet the exposed edges where the cut box intersects the pipe
# Let's try to fillet all edges on the open face caused by the cut
# Select edges nearly parallel to the Z axis on the cut face
fillet_radius = 0.02
result = pipe_cut.edges("<Z and |Y").fillet(fillet_radius)

result.val().exportStl("MCTS_with_CoT.stl")