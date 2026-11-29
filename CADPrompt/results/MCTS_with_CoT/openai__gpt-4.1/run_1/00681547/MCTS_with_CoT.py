import cadquery as cq

# Rectangle dimensions
rect_length = 0.043025  # along X
rect_width = 0.985934   # along Y
extrude_height = 1.39258

# Corner cut parameters
final_top_edge = rect_length - 1.19693
# Calculate the width of each top corner cut
cut_from_side = (rect_width - 0.563939) / 2

# Rectangle corners (starting from bottom left, CCW):
# (0,0), (rect_length,0), (rect_length,rect_width), (0,rect_width)

# Define points for the irregular hexagon profile
# Bottom left
p0 = (0, 0)
# Bottom right
p1 = (rect_length, 0)
# Right cut start (before top right corner)
p2 = (rect_length, rect_width - cut_from_side)
# Top right (after cutting corner)
p3 = (rect_length - final_top_edge, rect_width)
# Top left (after cutting corner)
p4 = (final_top_edge, rect_width)
# Left cut start (before top left corner)
p5 = (0, rect_width - cut_from_side)

# Create the profile
result = (
    cq.Workplane("XY")
    .polyline([p0, p1, p2, p3, p4, p5])
    .close()
    .extrude(extrude_height)
)

result.val().exportStl("MCTS_with_CoT.stl")