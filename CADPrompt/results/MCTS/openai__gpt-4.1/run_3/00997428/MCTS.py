import cadquery as cq

# Parameters
outer_diameter = 0.503822
inner_diameter = 0.426316
cylinder_height = 0.75
hollow_depth = 0.710526
rod_diameter = 0.05921
rod_length = 0.631579
top_margin = 0.049342

# 1. Create the outer cylinder (bucket body)
bucket = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(cylinder_height)
)

# 2. Hollow the cylinder from the top (leave bottom thickness)
bucket = (
    bucket
    .faces("+Z").workplane()
    .circle(inner_diameter / 2)
    .cutBlind(-hollow_depth)
)

# 3. Create the horizontal rod slightly below the top edge
y_rod = 0  # centered
z_rod = cylinder_height - top_margin  # distance from bottom
x_rod = 0  # centered

rod = (
    cq.Workplane("XZ")
    .center(0, z_rod)
    .circle(rod_diameter / 2)
    .extrude(rod_length, both=True)
)

# 4. Combine bucket and rod
result = bucket.union(rod)

# 5. Export to STL
result.val().exportStl("MCTS.stl")