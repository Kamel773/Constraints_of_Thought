import cadquery as cq

# Dimensions
L = 0.75          # length of main prism
W = 0.28043       # width of main prism
H = 0.02045       # height of main prism

cut_L = 0.318403  # length of cut-out
cut_W = 0.157741  # width of cut-out
cut_offset = 0.021963  # offset above width midpoint

# Create main prism
part = cq.Workplane("XY").box(L, W, H, centered=(True, True, True))

# Compute cut-out center position relative to part center
cut_x = 0  # Centered along length
# Centered along width + offset upwards (positive Y direction)
cut_y = cut_offset
cut_z = 0  # Through entire height, so centered

# Cut out the smaller rectangle
part = part.cut(
    cq.Workplane("XY")
    .transformed(offset=(cut_x, cut_y, 0))
    .box(cut_L, cut_W, H + 0.002, centered=(True, True, True))
)

# Rotate the part by -90 degrees around X axis
part = part.rotate((0,0,0), (1,0,0), -90)

# Export to STL
part.val().exportStl("ToT.stl")