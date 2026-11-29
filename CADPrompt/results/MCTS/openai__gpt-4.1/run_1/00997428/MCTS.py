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
rod_margin_top = 0.049342

# 1. Create the outer cylinder (bucket body)
bucket = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(height)
)

# 2. Hollow the cylinder by cutting a concentric smaller cylinder from the top
bucket = (
    bucket.faces("+Z").workplane()
    .circle(inner_radius)
    .cutBlind(-hollow_depth)
)

# 3. Create the horizontal rod (handle)
# The rod axis is along the X-axis, centered at Y=0
# Z position: height - rod_margin_top (from the bottom)
rod_center_z = height - rod_margin_top
rod = (
    cq.Workplane("YZ")
    .center(0, rod_center_z)
    .circle(rod_radius)
    .extrude(rod_length, both=True)
)

# 4. Combine the rod and the bucket
model = bucket.union(rod)

# 5. Export as STL
model.val().exportStl("MCTS.stl")