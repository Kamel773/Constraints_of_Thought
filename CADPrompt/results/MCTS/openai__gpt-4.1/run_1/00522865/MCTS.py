import cadquery as cq

# Step 1: Create the base
base_length = 1.5
base_width = 1.2
base_height = 0.147638

result = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height)
)

# Step 2: Cut centered rectangular pocket from the base
pocket_length = 0.975
pocket_width = 0.675
pocket_depth = 0.11811

# Use result.faces("<Z")[0] to select a single face (coplanar)
result = (
    result.faces("<Z").workplane(centerOption="CenterOfBoundBox")
    .rect(pocket_length, pocket_width)
    .cutBlind(pocket_depth)
)

# Step 3: Add centered second rectangle on top of base
second_rect_length = 1.25274
second_rect_width = 0.982742
second_rect_height = 0.041339

result = (
    result.faces(">Z").workplane(centerOption="CenterOfBoundBox")
    .rect(second_rect_length, second_rect_width)
    .extrude(second_rect_height)
)

# Step 4: Add third rectangle on top of second rectangle at specified offset
third_rect_length = 0.059055
third_rect_width = 0.11811
third_rect_height = 0.088583

# Offsets from second rectangle edges
third_rect_offset_y = (second_rect_width / 2) - 0.314204 - (third_rect_width / 2)
third_rect_offset_x = (second_rect_length / 2) - 0.390573 - (third_rect_length / 2)

# First third rectangle (one side)
result = (
    result.faces(">Z").workplane(centerOption="CenterOfBoundBox")
    .transformed(offset=(third_rect_offset_x, third_rect_offset_y, 0))
    .rect(third_rect_length, third_rect_width)
    .extrude(third_rect_height)
)

# Step 5: Mirror the third rectangle to the opposite side (mirror across Y axis through center)
result = (
    result.faces(">Z").workplane(centerOption="CenterOfBoundBox")
    .transformed(offset=(-third_rect_offset_x, third_rect_offset_y, 0))
    .rect(third_rect_length, third_rect_width)
    .extrude(third_rect_height)
)

# Step 6: Move assembly so base is centered vertically at its half height
# The base was created on the XY plane, so its bottom is at -base_height/2
# We want the base to be centered at Z = base_height/2, i.e. move up by base_height/2
result = result.translate((0, 0, base_height/2))

# Export to STL
result.val().exportStl("MCTS.stl")