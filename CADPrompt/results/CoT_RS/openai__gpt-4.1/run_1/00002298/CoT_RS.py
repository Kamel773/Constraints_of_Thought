import cadquery as cq

# Dimensions
length = 0.75
width = 0.28043
height = 0.02045

cut_length = 0.318403
cut_width = 0.157741
cut_depth = height  # cut all the way through

# Offset for cut-out along the width
offset_y = 0.021963

# Build main prism (centered at (0, 0, 0))
main = cq.Workplane('XY').box(length, width, height, centered=(True, True, True))

# Compute center position for the cut-out
cut_center_x = 0  # centered along length
cut_center_y = offset_y  # offset above width midpoint
cut_center_z = 0  # through entire height

# Make the cut-out
cutout = (
    cq.Workplane('XY')
    .transformed(offset=(cut_center_x, cut_center_y, 0))
    .box(cut_length, cut_width, cut_depth, centered=(True, True, True))
)

# Subtract the cut-out from the main prism
part = main.cut(cutout)

# Rotate by -90 degrees around the x-axis
part = part.rotate((0,0,0), (1,0,0), -90)

# Export to STL
part.val().exportStl("CoT_RS.stl")
