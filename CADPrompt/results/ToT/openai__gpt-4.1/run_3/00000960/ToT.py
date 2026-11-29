import cadquery as cq

# Dimensions
base_length = 0.75
base_width = 0.75
base_height = 0.00195

small_length = 0.281257
small_width = 0.0625

# Create base rectangle
base = cq.Workplane("XY").box(base_length, base_width, base_height, centered=(True, True, False))

# Calculate position for the small rectangle
# The right edge of the base is at x = +base_length/2
# The small rectangle should be centered vertically at y = 0 (since base is centered at origin)
# Its bottom face should be at z = 0 (same as base)

small_x = base_length/2 + small_length/2
small_y = 0  # centered vertically
small_z = 0  # bottom face at z=0

# Create the small rectangle and combine
result = base.union(
    cq.Workplane("XY")
      .transformed(offset=(small_x, small_y, small_z))
      .box(small_length, small_width, base_height, centered=(True, True, False))
)

# Export STL
result.val().exportStl("ToT.stl")