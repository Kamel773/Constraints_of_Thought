import cadquery as cq

# Dimensions
base_length = 0.75
base_width = 0.75
base_height = 0.00195
ext_length = 0.281257
ext_width = 0.0625

# Create base rectangle and extrude
base = cq.Workplane("XY").rect(base_length, base_width).extrude(base_height)

# Calculate center of extension rectangle
ext_left_x = base_length / 2
ext_center_x = ext_left_x + ext_length / 2
ext_center_y = 0  # Centered vertically on Y

# Extension's bottom edge should be halfway up the base's height,
# so its center is offset above the base's center by (ext_width/2)
ext_center_y = (ext_width / 2)

# Place and extrude the extension rectangle
extension = (
    cq.Workplane("XY")
    .center(ext_center_x, ext_center_y)
    .rect(ext_length, ext_width)
    .extrude(base_height)
)

# Combine the base and extension
result = base.union(extension)

result.val().exportStl("MCTS_with_CoT.stl")