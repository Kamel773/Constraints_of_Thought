import cadquery as cq

# Box dimensions
length = 0.043025  # along X
width = 0.985934   # along Y
height = 1.39258   # extrusion (Z)

# Hexagon cut parameters
cut_width = (width - 0.563939) / 2
hex_top_y = length
hex_top_edge_len = length - 1.19693  # height of the box minus 1.19693 units (along X)

# The rectangle base is at Y=0, the top is at Y=width
# The rectangle runs from X=0 to X=length

# Points for irregular hexagon (starting bottom left, counterclockwise):
p0 = (0, 0)  # Bottom left
p1 = (length, 0)  # Bottom right
p2 = (length, width - cut_width)  # Up right edge to cut start
p3 = (length - ((length - hex_top_edge_len) / 2), width)  # Top right cut point
p4 = ((length - hex_top_edge_len) / 2, width)  # Top left cut point
p5 = (0, width - cut_width)  # Up left edge to cut start

# Sketch the hexagon
result = (
    cq.Workplane("XY")
    .polyline([p0, p1, p2, p3, p4, p5, p0])
    .close()
    .extrude(height)
)

# Export as STL
result.val().exportStl("MCTS_with_CoT.stl")