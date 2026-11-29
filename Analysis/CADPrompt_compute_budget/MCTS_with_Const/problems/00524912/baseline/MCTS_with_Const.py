import cadquery as cq

# Dimensions
L1 = 0.416808  # Large rectangle length (X)
W1 = 0.033235  # Large rectangle width (Y)
H1 = 0.75      # Large rectangle extrusion (Z)

L2 = 0.211685  # Small rectangle length (Y when in YZ)
W2 = 0.065736  # Small rectangle width (Z when in YZ)
H2 = 0.411987  # Small rectangle extrusion (X)

padding = 0.0065309  # Padding from base of large rectangle

# Create the large rectangle (door) in XY, extruded along Z
large_rect = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(L1, W1)
    .extrude(H1)
)

# The large rectangle base is at Z=0, top at Z=H1

# The small rectangle (hinge) is to be in the YZ plane, extruded along X, centered at same point as large rectangle, rotated 90 deg about Z
# Small rectangle's local center is (0,0,0), so we need to position it
# Extrude along X (after rotation)
small_rect = (
    cq.Workplane("YZ")
    .center(0,0)
    .rect(L2, W2)
    .extrude(H2)
)

# To position: center Y and Z with the large rectangle, extrude along +X, so base at X=0. 
# We want one face of the small rectangle to touch one edge of the large rectangle, with a padding from the base (Z=0) of the large rectangle.
# Let's pick the edge at X = -L1/2 (left edge). So the small rectangle's X=0 face should be at X = -L1/2.
# Its extrusion is along +X, so it runs from X = -L1/2 to X = -L1/2 + H2.
# Center Y: same as large rectangle (Y=0). Center Z: the small rectangle's Z-center should be at Z = padding + W2/2.

# So, translate by:
# X: -L1/2 (to attach to left face)
# Y: 0
# Z: padding + W2/2

small_rect_pos = (
    small_rect
    .translate(( -L1/2, 0, padding + W2/2 ))
)

# Fuse (union) the two solids
result = large_rect.union(small_rect_pos)

# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
