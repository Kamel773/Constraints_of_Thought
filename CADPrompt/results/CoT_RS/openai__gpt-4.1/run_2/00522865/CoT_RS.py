import cadquery as cq

# Step 1: Create the rectangular base
length_base = 1.5
width_base = 1.2
height_base = 0.147638
base = cq.Workplane("XY").box(length_base, width_base, height_base)

# Step 2: Cut out the central rectangular hollow
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811
# The hollow is centered on the base, so subtract box from center, starting at the top face
base = base.faces(">Z").workplane(centerOption="CenterOfMass").rect(hollow_length, hollow_width).cutBlind(-hollow_depth)

# Step 3: Add the second rectangle ("platform") on top of the base, centered
second_length = 1.25274
second_width = 0.982742
second_height = 0.041339
# The Z position is at the top of the base
z_pos_second = height_base / 2 + second_height / 2
assembly = base.union(
    cq.Workplane("XY")
    .transformed(offset=(0, 0, z_pos_second))
    .box(second_length, second_width, second_height)
)

# Step 4: Add the third rectangle (small block) on top of the second rectangle, at the specified offset
third_length = 0.059055
third_width = 0.11811
third_height = 0.088583
# The top of the second rectangle is at: height_base/2 + second_height
z_pos_third = height_base / 2 + second_height + third_height / 2
# The offsets from the end and side of the second rectangle:
# The reference is the *center* of the second rectangle
# From the end: positive X direction (assuming)
third_x_offset = (second_length / 2) - 0.390573 - (third_length / 2)
third_y_offset = (second_width / 2) - 0.314204 - (third_width / 2)
# Place the first small block
assembly = assembly.union(
    cq.Workplane("XY")
    .transformed(offset=(third_x_offset, third_y_offset, z_pos_third))
    .box(third_length, third_width, third_height)
)

# Step 5: Mirror the third rectangle to the opposite side (along Y axis)
# This requires negating the Y offset
assembly = assembly.union(
    cq.Workplane("XY")
    .transformed(offset=(third_x_offset, -third_y_offset, z_pos_third))
    .box(third_length, third_width, third_height)
)

# Step 6: Translate the entire assembly so that the base is centered vertically at its half height (i.e., bottom of base at Z=0)
# Currently, the model's base is centered at Z=0, so we need to move it up by height_base/2
final_model = assembly.translate((0, 0, height_base / 2))

# Export
final_model.val().exportStl("CoT_RS.stl")
