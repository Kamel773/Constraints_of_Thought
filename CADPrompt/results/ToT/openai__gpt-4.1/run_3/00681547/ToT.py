import cadquery as cq

# Dimensions
length = 0.043025  # x-direction (short)
width = 0.985934   # y-direction (long)
extrude_height = 1.39258

# Top edge after cuts
cut_length = width - 1.19693  # top edge after cuts
cut_width_from_edge = (width - 0.563939) / 2  # how far along the top edge the cut occurs

# Rectangle base (lying in XY plane)
# We'll build the profile in the XY plane, extrude along Z
# Rectangle origin is at (0, 0)

# Points:
# Start at lower left and go counterclockwise
# (0,0): lower left
# (length,0): lower right
# (length, width): upper right
# (0, width): upper left

# After cuts, need to determine the positions of the 6 points:
# Lower left: (0, 0)
# Lower right: (length, 0)
# Top right cut point: (length, width - cut_width_from_edge)
# Top edge right: (length, width - cut_width_from_edge - cut_length)
# Top edge left: (0, width - cut_width_from_edge - cut_length)
# Top left cut point: (0, width - cut_width_from_edge)

p0 = (0, 0)
p1 = (length, 0)
p2 = (length, width - cut_width_from_edge)
p3 = (length, width - cut_width_from_edge - cut_length)
p4 = (0, width - cut_width_from_edge - cut_length)
p5 = (0, width - cut_width_from_edge)

# Build the wire
result = (
    cq.Workplane("XY")
    .polyline([p0, p1, p2, p3, p4, p5, p0])
    .close()
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("ToT.stl")