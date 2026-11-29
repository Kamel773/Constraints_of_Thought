import cadquery as cq

# Step 1: Create the outer cylinder (bucket body)
outer_diameter = 0.503822
height = 0.75
bucket = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 2: Hollow out the bucket
inner_diameter = 0.426316
hollow_depth = 0.710526
# Use '.faces().workplane()' only if it selects a single planar face
bucket = (
    bucket.faces(">Z")  # Select only the single top planar face
    .workplane()
    .circle(inner_diameter / 2)
    .cutBlind(-hollow_depth)
)

# Step 3: Create the horizontal rod (handle)
rod_diameter = 0.05921
rod_length = 0.631579
rod_offset_from_top = 0.049342

# The rod will be centered along the X-axis, passing through the Y axis at height
rod_center_z = height - rod_offset_from_top
rod = (
    cq.Workplane("YZ")
    .center(0, rod_center_z)
    .circle(rod_diameter / 2)
    .extrude(rod_length, both=True)
)

# Step 4: Combine bucket and rod
result = bucket.union(rod)

# Step 5: Export as STL
result.val().exportStl("CoT.stl")
