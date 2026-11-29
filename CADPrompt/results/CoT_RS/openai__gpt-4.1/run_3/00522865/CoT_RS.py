import cadquery as cq

# 1. Create the rectangular base
base_length = 1.5
base_width = 1.2
base_height = 0.147638
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# 2. Cut out the central rectangular hollow
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811
# The hollow is centered, so z-offset is from the top face down
hollow = (
    cq.Workplane("XY")
    .workplane(offset=(base_height/2 - hollow_depth/2))
    .box(hollow_length, hollow_width, hollow_depth)
)
base = base.cut(hollow)

# 3. Add the second rectangle on top, centered
second_length = 1.25274
second_width = 0.982742
second_height = 0.041339
second_z = base_height/2 + second_height/2
second_box = (
    cq.Workplane("XY")
    .workplane(offset=second_z)
    .box(second_length, second_width, second_height)
)
assembly = base.union(second_box)

# 4. Add the third rectangle on top of the second rectangle, offset from the edge
third_length = 0.059055
third_width = 0.11811
third_height = 0.088583
# Offsets from edges of second rectangle
third_offset_x = (second_length/2) - 0.390573 - (third_length/2)
third_offset_y = (second_width/2) - 0.314204 - (third_width/2)
third_z = base_height + second_height + third_height/2
third_box = (
    cq.Workplane("XY")
    .workplane(offset=third_z)
    .transformed(offset=(third_offset_x, third_offset_y, 0))
    .box(third_length, third_width, third_height)
)
assembly = assembly.union(third_box)

# 5. Mirror the third rectangle to the opposite side (mirror in Y)
mirror_box = (
    cq.Workplane("XY")
    .workplane(offset=third_z)
    .transformed(offset=(third_offset_x, -third_offset_y, 0))
    .box(third_length, third_width, third_height)
)
assembly = assembly.union(mirror_box)

# 6. Translate assembly so base is centered vertically at its half height
# Currently, the base's center is at Z=0; we want it at Z=base_height/2
final = assembly.translate((0, 0, base_height/2))

# Export as STL
final.val().exportStl("CoT_RS.stl")
