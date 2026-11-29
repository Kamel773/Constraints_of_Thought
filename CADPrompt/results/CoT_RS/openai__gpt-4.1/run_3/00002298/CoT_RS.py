import cadquery as cq

# Dimensions
L = 0.75        # length of main prism
W = 0.28043     # width of main prism
H = 0.02045     # height of main prism

cut_L = 0.318403    # length of cut-out
cut_W = 0.157741    # width of cut-out
cut_D = H + 1e-4    # depth of cut-out (goes through)

# Offset for cut-out along width
offset_y = 0.021963

# Build main prism (centered at origin)
main = cq.Workplane("XY").box(L, W, H)

# Calculate center position for cut-out
# Centered along length: x=0
# Along width: y = offset from midpoint
cut_x = 0
cut_y = offset_y
cut_z = 0  # on top face, cut down

# Make the cut-out (remove material)
cut = (
    cq.Workplane("XY")
    .transformed(offset=(cut_x, cut_y, H/2 - cut_D/2))
    .box(cut_L, cut_W, cut_D)
)

result = main.cut(cut)

# Rotate -90 deg around x-axis
result = result.rotate((0,0,0), (1,0,0), -90)

# Center the part in 3D space (move so base sits at z=0, center at origin)
# After rotation, the original height H is now along Y
# The part is centered at origin already, so just move along Z as needed
result = result.translate((0,0,H/2))

# Export to STL
result.val().exportStl("CoT_RS.stl")