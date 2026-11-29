import cadquery as cq

# Dimensions
L = 0.75          # Length of main prism
W = 0.28043       # Width of main prism
H = 0.02045       # Height of main prism

cut_L = 0.318403      # Length of cut-out
cut_W = 0.157741      # Width of cut-out
cut_offset = 0.021963 # Offset from width midpoint (along Y axis)

# Create the main rectangular prism
main = (
    cq.Workplane("XY")
    .box(L, W, H)
)

# Calculate cut-out center position
# Centered along X; along Y, move above the midpoint by cut_offset
cut_center_x = 0  # Centered along length
cut_center_y = cut_offset  # Above midpoint by offset
cut_center_z = 0  # Cut through entire height

# Create the cut-out as a box and subtract
part = (
    main.cut(
        cq.Workplane("XY")
        .transformed(offset=(cut_center_x, cut_center_y, 0))
        .box(cut_L, cut_W, H + 1e-3)  # Slightly larger in Z for through-cut
    )
)

# Rotate the entire part -90 degrees around the X axis
part = part.rotate((0,0,0), (1,0,0), -90)

# Adjust position so that the part is centered in 3D space (center at origin)
# After rotation, the axes swap: Y becomes Z and Z becomes -Y
# We'll translate so that the center of geometry is at (0,0,0)
# After rotation, the extents are:
# X: unchanged
# Y: was Z, so height H
# Z: was Y, so width W

# To center at origin:
part = part.translate((0, 0, 0))  # Already centered due to box construction at (0,0,0)

# Export as STL
part.val().exportStl("CoT.stl")
