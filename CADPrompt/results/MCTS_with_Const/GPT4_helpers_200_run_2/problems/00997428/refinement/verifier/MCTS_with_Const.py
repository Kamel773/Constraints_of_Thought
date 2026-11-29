import cadquery as cq

# Parameters
outer_diameter = 0.503822
outer_radius = outer_diameter / 2
cylinder_height = 0.75
inner_diameter = 0.426316
inner_radius = inner_diameter / 2
hollow_depth = 0.710526
rod_diameter = 0.05921
rod_radius = rod_diameter / 2
rod_length = 0.631579
margin_from_top = 0.049342

# Step 1: Create the outer cylinder (bucket body)
result = cq.Workplane("XY").circle(outer_radius).extrude(cylinder_height)

# Step 2: Hollowing - cut inner cylinder (not through)
result = result.faces(">Z").workplane().circle(inner_radius).extrude(-hollow_depth)

# Step 3: Create and position the horizontal rod (handle)
# The rod passes through the cylinder with margin from top edge
rod_z = cylinder_height - margin_from_top - (rod_diameter / 2)
rod = (
    cq.Workplane("YZ")
    .center(0, 0)
    .workplane(offset=rod_z)
    .center(0, 0)
    .circle(rod_radius)
    .extrude(rod_length, both=True)
)

# Union the rod to the bucket
result = result.union(rod)

result.val().exportStl("MCTS_with_Const.stl")
