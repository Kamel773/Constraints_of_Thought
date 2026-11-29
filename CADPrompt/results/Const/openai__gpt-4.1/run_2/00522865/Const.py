import cadquery as cq

# Step 1: Create the rectangular base
base_length = 1.5
base_width = 1.2
base_height = 0.147638
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Step 2: Cut the centered rectangular hollow from the base
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811
# The hollow is centered on the base and starts from the top face
offset_z_hollow = (base_height/2) - (hollow_depth/2)
base = base.cut(
    cq.Workplane("XY")
    .center(0, 0)
    .transformed(offset=(0, 0, offset_z_hollow))
    .box(hollow_length, hollow_width, hollow_depth)
)

# Step 3: Add the second rectangle (platform2) on top of the base, centered
platform2_length = 1.25274
platform2_width = 0.982742
platform2_height = 0.041339
platform2_z = (base_height/2) + (platform2_height/2)
platform2 = cq.Workplane("XY").center(0, 0).transformed(offset=(0,0,platform2_z)).box(platform2_length, platform2_width, platform2_height)
assembly = base.union(platform2)

# Step 4: Place the third rectangle (rect3) on top of platform2, at specified offsets from one end and one side
rect3_length = 0.059055
rect3_width = 0.11811
rect3_height = 0.088583
# Offset from one end and one side
rect3_offset_x = (platform2_length / 2) - 0.390573 - (rect3_length / 2)
rect3_offset_y = (platform2_width / 2) - 0.314204 - (rect3_width / 2)
rect3_z = platform2_z + (platform2_height / 2) + (rect3_height / 2)
rect3 = cq.Workplane("XY").transformed(offset=(rect3_offset_x, rect3_offset_y, rect3_z)).box(rect3_length, rect3_width, rect3_height)
assembly = assembly.union(rect3)

# Step 5: Mirror the third rectangle to the opposite edge (mirror in Y)
rect3_mirrored = cq.Workplane("XY").transformed(offset=(rect3_offset_x, -rect3_offset_y, rect3_z)).box(rect3_length, rect3_width, rect3_height)
assembly = assembly.union(rect3_mirrored)

# Step 6: Translate the entire assembly so the base is centered vertically at its half height (midplane z=0)
# The base's center is at z=0. By default, all boxes are centered, so the z=0 plane is the base's midplane.
# However, after all additions, the coordinate system may have shifted, so ensure it's centered at z=0.
# We'll move the entire assembly so the base midplane is at z=0.
# The base's center is at z=0 already, so no translation needed. But if you want to enforce it:
# Compute the center of the base's bounding box
minz = assembly.val().BoundingBox().zmin
maxz = assembly.val().BoundingBox().zmax
center_z = (minz + maxz) / 2
assembly = assembly.translate((0, 0, -center_z))

# Export as STL
assembly.val().exportStl("Const.stl")