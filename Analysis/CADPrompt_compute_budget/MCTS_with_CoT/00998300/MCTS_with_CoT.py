import cadquery as cq

# Dimensions (in meters)
vertical_length = 0.036
vertical_width = 0.0135
vertical_height = 0.9

horizontal_length = 0.24
horizontal_width = 0.0135
horizontal_height = 0.036

# Create the vertical stem (main body)
vertical = (
    cq.Workplane("XY")
    .rect(vertical_length, vertical_width)
    .extrude(vertical_height)
)

# Calculate position for the horizontal crossbar
# Place it 0.15m below the top, so its base is at (vertical_height - 0.15 - horizontal_height)
z_pos = vertical_height - 0.15 - horizontal_height / 2

# Center the horizontal rectangle along the X axis of the vertical stem
# The vertical stem is centered at (0,0), so we can place the crossbar at (0, z_pos)
horizontal = (
    cq.Workplane("XY")
    .workplane(offset=z_pos)
    .rect(horizontal_length, horizontal_width)
    .extrude(horizontal_height)
)

# Combine both parts
result = vertical.union(horizontal)

result.val().exportStl("MCTS_with_CoT.stl")