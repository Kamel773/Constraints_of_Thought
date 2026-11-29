import cadquery as cq

# Dimensions
base_length = 0.75
base_width = 0.658737
base_height = 0.284211
step_length = 0.347368
step_height = 0.135789

# Start a new workplane at the origin
result = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    # Draw base rectangle (bottom left corner at origin)
    .lineTo(base_length, 0)
    .lineTo(base_length, base_height)
    .lineTo(0, base_height)
    .close()
    # Draw step rectangle (on top of base, aligned to left)
    .moveTo(0, base_height)
    .lineTo(step_length, base_height)
    .lineTo(step_length, base_height + step_height)
    .lineTo(0, base_height + step_height)
    .close()
    # Extrude the 2D profile along Y for the width
    .extrude(base_width)
)

# Export to STL
result.val().exportStl("ToT.stl")