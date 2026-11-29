import cadquery as cq

# Parameters
outer_diameter = 0.503822
outer_radius = outer_diameter / 2
height = 0.75
inner_diameter = 0.426316
inner_radius = inner_diameter / 2
hollow_depth = 0.710526
rod_diameter = 0.05921
rod_radius = rod_diameter / 2
rod_length = 0.631579
margin_top = 0.049342

# 1. Create the outer cylinder (bucket body)
bucket = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(height)
)

# 2. Hollow out the inside, leaving bottom thickness
bucket = (
    bucket
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(inner_radius)
    .cutBlind(-hollow_depth)
)

# 3. Create the horizontal rod (handle)
# The rod should go through the bucket, just below the top, with margin from the top
rod_center_z = height - margin_top
rod = (
    cq.Workplane("YZ")
    .center(0, rod_center_z)
    .circle(rod_radius)
    .extrude(rod_length, both=True)
)

# 4. Combine bucket and rod
assembly = bucket.union(rod)

# 5. Export as STL
assembly.val().exportStl("MCTS.stl")