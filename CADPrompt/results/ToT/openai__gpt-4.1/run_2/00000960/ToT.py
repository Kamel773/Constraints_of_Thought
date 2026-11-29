import cadquery as cq

# Dimensions
main_length = 0.75
main_width = 0.75
main_height = 0.00195

small_length = 0.281257
small_width = 0.0625

# Base rectangle
main_rect = (
    cq.Workplane("XY")
    .box(main_length, main_width, main_height, centered=(True, True, False))
)

# Calculate center position for small rectangle
# Attach to right edge, halfway up main rectangle's height (in Y), at base (Z=0)
offset_x = main_length / 2 + small_length / 2
offset_y = 0  # Centered vertically
offset_z = 0  # At base

small_rect = (
    cq.Workplane("XY")
    .transformed(offset=(offset_x, offset_y, offset_z))
    .box(small_length, small_width, main_height, centered=(True, True, False))
)

# Combine the two
result = main_rect.union(small_rect)

# Export to STL
result.val().exportStl("ToT.stl")