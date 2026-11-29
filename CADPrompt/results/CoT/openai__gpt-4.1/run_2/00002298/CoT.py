import cadquery as cq

# Dimensions
L = 0.75         # Length of main prism
W = 0.28043      # Width of main prism
H = 0.02045      # Height of main prism

cut_L = 0.318403     # Length of cut-out
cut_W = 0.157741     # Width of cut-out
cut_offset = 0.021963  # Offset above width midpoint

# Create main prism
main = cq.Workplane("XY").box(L, W, H)

# Calculate center position for the cut-out (relative to main prism center)
cut_x = 0  # Centered along length
cut_y = cut_offset  # Offset above width midpoint
cut_z = 0  # Through the top face

# Make the cut-out (cut all the way through the height)
cutout = (
    cq.Workplane("XY")
    .center(cut_x, cut_y)
    .rect(cut_L, cut_W)
    .extrude(H + 0.001)  # Slightly more than H to ensure a through-cut
)

# Cut the cutout from main
result = main.cut(cutout)

# Rotate -90 deg around X-axis
result = result.rotate((0,0,0), (1,0,0), -90)

# Optionally, center the part in 3D space (main prism was centered at origin)
# We can ensure Z=0 is at the base after rotation:
# After rotation, the original Z (height) is now the Y axis
# So shift in Z by H/2 to bring the base to Z=0
result = result.translate((0,0,H/2))

# Export as STL
result.val().exportStl("CoT.stl")
