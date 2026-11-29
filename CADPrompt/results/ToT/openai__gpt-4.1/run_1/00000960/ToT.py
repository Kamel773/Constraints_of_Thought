import cadquery as cq

# Main (base) rectangle dimensions
base_length = 0.75
base_width = 0.75
base_height = 0.00195

# Second (small) rectangle dimensions
small_length = 0.281257
small_width = 0.0625
small_height = base_height  # Same thickness for both

# Create the main rectangle (base)
base = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height, centered=(True, True, False))
)

# Calculate the position to attach the small rectangle to the right edge, halfway up
# Center of base is at (0,0,0)
# Right edge x = +base_length/2
# Halfway up along y: y = 0 (center)
# Place the small rectangle so that its left face aligns with the right face of the base
small_x = base_length / 2 + small_length / 2
small_y = 0  # aligned at center
small_z = 0  # bottom faces aligned

small_rect = (
    cq.Workplane("XY")
    .box(small_length, small_width, small_height, centered=(True, True, False))
    .translate((small_x, small_y, 0))
)

# Combine the two solids
assembly = base.union(small_rect)

# Export to STL
assembly.val().exportStl("ToT.stl")