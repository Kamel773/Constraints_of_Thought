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

# Step 1: Create a new solid body (outer cylinder, main body)
result = cq.Workplane("XY").circle(outer_radius).extrude(cylinder_height)

# Step 2: Hollowing - cut inner cylinder (not through)
result = result.faces("<Z").workplane().circle(inner_radius).extrude(-hollow_depth)

# Step 3: Create and position the horizontal rod (handle)
# The rod should pass through the cylinder slightly above the hollow
rod_y = 0  # Centered in Y
distance_from_top = margin_from_top
rod_z = cylinder_height - distance_from_top - (rod_diameter / 2)

result = result.union(
    cq.Workplane("XY")
    .center(0, 0)
    .workplane(offset=rod_z)
    .center(0, 0)
    .circle(rod_radius)
    .extrude(rod_length, both=True, combine=False)
    .translate((0, 0, 0))
)

result = result

result.val().exportStl("MCTS_with_Const.stl")