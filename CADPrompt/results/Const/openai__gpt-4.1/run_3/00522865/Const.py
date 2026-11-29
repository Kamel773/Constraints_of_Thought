import cadquery as cq

# Step 1: Create the main rectangular base
base_length = 1.5
base_width = 1.2
base_height = 0.147638
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Step 2: Cut a centered rectangular hollow from the base
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811
# The cavity starts at the top of the base and cuts downward
hollow = (
    cq.Workplane("XY")
    .workplane(offset=(base_height/2)-(hollow_depth/2))
    .box(hollow_length, hollow_width, hollow_depth)
)
base = base.cut(hollow)

# Step 3: Add a second rectangle (platform) on top of the base, centered
platform_length = 1.25274
platform_width = 0.982742
platform_height = 0.041339
platform = (
    cq.Workplane("XY")
    .workplane(offset=base_height/2 + platform_height/2)
    .box(platform_length, platform_width, platform_height)
)
assembly = base.union(platform)

# Step 4: Create the third, small rectangle (rect3) on top of the platform, offset from one end and one side
rect3_length = 0.059055
rect3_width = 0.11811
rect3_height = 0.088583
# The platform's lower left corner (corner1) is at (-platform_length/2, -platform_width/2)
# The center of rect3 is offset by dx and dy from that corner
rect3_offset_x = 0.390573
rect3_offset_y = 0.314204
rect3_center_x = -platform_length/2 + rect3_offset_x + rect3_length/2
rect3_center_y = -platform_width/2 + rect3_offset_y + rect3_width/2
rect3_center_z = base_height/2 + platform_height + rect3_height/2
rect3 = (
    cq.Workplane("XY")
    .workplane(offset=rect3_center_z)
    .center(rect3_center_x, rect3_center_y)
    .box(rect3_length, rect3_width, rect3_height)
)
assembly = assembly.union(rect3)

# Step 5: Mirror the third rectangle to the opposite side of the platform (across X axis)
# Mirrored position: X is reflected about the center, while Y offset remains the same
mirror_rect3_center_x = platform_length/2 - rect3_offset_x - rect3_length/2
mirror_rect3_center_y = rect3_center_y
mirror_rect3 = (
    cq.Workplane("XY")
    .workplane(offset=rect3_center_z)
    .center(mirror_rect3_center_x, mirror_rect3_center_y)
    .box(rect3_length, rect3_width, rect3_height)
)
assembly = assembly.union(mirror_rect3)

# Step 6: Translate the entire assembly so the base is centered at Z = base_height/2
# At this point, the base is centered at Z = 0, so we need to move the assembly up by base_height/2
final = assembly.translate((0, 0, base_height/2))

# Export STL
final.val().exportStl("Const.stl")