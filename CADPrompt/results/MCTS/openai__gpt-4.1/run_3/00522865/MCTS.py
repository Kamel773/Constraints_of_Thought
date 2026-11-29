import cadquery as cq

# Dimensions
base_length = 1.5
base_width = 1.2
base_height = 0.147638

pocket_length = 0.975
pocket_width = 0.675
pocket_depth = 0.11811

second_length = 1.25274
second_width = 0.982742
second_height = 0.041339

third_length = 0.059055
third_width = 0.11811
third_height = 0.088583

third_offset_end = 0.390573  # Distance from end of second rectangle to third rectangle
third_offset_side = 0.314204 # Distance from side of second rectangle to third rectangle

# 1. Create base
result = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height)
)

# 2. Cut centered pocket in base
result = (
    result.faces("+Z").workplane(centerOption="CenterOfMass")
    .rect(pocket_length, pocket_width)
    .cutBlind(-pocket_depth)
)

# 3. Add second rectangle, centered on top of base
result = (
    result.faces("<Z").workplane(centerOption="CenterOfMass")    # <<== FIX: use <Z for topmost face
    .rect(second_length, second_width)
    .extrude(second_height)
)

# 4. Add third rectangle on top of second rectangle, positioned by offsets
# Calculate position relative to center of second rectangle
# Positive X is along length, positive Y is along width
# The second rectangle's center is at (0,0)
third_center_x = (second_length / 2) - third_offset_end - (third_length / 2)
third_center_y = (second_width / 2) - third_offset_side - (third_width / 2)

# Place first third rectangle
result = (
    result.faces("<Z").workplane(centerOption="CenterOfMass")   # <<== FIX: <Z for the newly extruded second rectangle
    .transformed(offset=(third_center_x, third_center_y, 0))
    .rect(third_length, third_width)
    .extrude(third_height)
)

# 5. Mirror the third rectangle to the opposite side along Y axis
result = (
    result.faces("<Z").workplane(centerOption="CenterOfMass")    # <<== FIX: <Z for topmost face
    .transformed(offset=(third_center_x, -third_center_y, 0))
    .rect(third_length, third_width)
    .extrude(third_height)
)

# 6. Vertically center the base at its half height (move the whole object so that base spans from -base_height/2 to +base_height/2)
result = result.translate((0, 0, base_height / 2))

# Export as STL
result.val().exportStl("MCTS.stl")