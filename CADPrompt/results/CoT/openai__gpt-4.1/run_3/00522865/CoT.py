import cadquery as cq

# Step 1: Create the rectangular base
base_length = 1.5
base_width = 1.2
base_height = 0.147638
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Step 2: Cut out the central rectangular hollow
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811
# The hollow's top face is flush with the base's top, so offset down by (base_height - hollow_depth)/2
offset_z_hollow = (base_height - hollow_depth)/2
base = base.cut(
    cq.Workplane("XY")
    .transformed(offset=(0, 0, offset_z_hollow))
    .box(hollow_length, hollow_width, hollow_depth, centered=(True, True, False))
)

# Step 3: Add the second rectangle on top, centered
second_length = 1.25274
second_width = 0.982742
second_height = 0.041339
# Place on top of the base: z = base_height/2 + second_height/2
z_second = base_height/2 + second_height/2
assembly = base.union(
    cq.Workplane("XY")
    .transformed(offset=(0,0,z_second))
    .box(second_length, second_width, second_height)
)

# Step 4: Place the third rectangle on top of the second rectangle at specified offset
third_length = 0.059055
third_width = 0.11811
third_height = 0.088583
# The second rectangle's top face is at z = base_height + second_height/2
z_third = base_height + second_height + third_height/2
# The offset is from the end and side of the second rectangle
x_offset = (second_length/2) - 0.390573 - (third_length/2)
y_offset = (second_width/2) - 0.314204 - (third_width/2)
# First third rectangle
assembly = assembly.union(
    cq.Workplane("XY")
    .transformed(offset=(x_offset, y_offset, z_third))
    .box(third_length, third_width, third_height)
)

# Step 5: Mirror the third rectangle on the opposite side (mirror along Y)
assembly = assembly.union(
    cq.Workplane("XY")
    .transformed(offset=(x_offset, -y_offset, z_third))
    .box(third_length, third_width, third_height)
)

# Step 6: Translate so that the base is centered vertically at its half height
# The current model's bottom is at z = 0, so shift down by base_height/2
final = assembly.translate((0, 0, -base_height/2))

# Export to STL
final.val().exportStl("CoT.stl")
