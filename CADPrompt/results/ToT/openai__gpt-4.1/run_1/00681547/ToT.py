import cadquery as cq

# Parameters
tile_length = 0.043025  # X direction
box_width = 0.985934    # Y direction
extrude_height = 1.39258

# Cut parameters
top_edge_length = tile_length - 1.19693  # Remaining top edge length
top_edge_length = max(0, top_edge_length)  # Prevent negative length

cut_width = (box_width - 0.563939) / 2  # Amount to cut from left and right at top

# Define points of the irregular hexagon (CCW from bottom left)
p1 = (0, 0)  # Bottom left
p2 = (box_width, 0)  # Bottom right
p3 = (box_width, tile_length - cut_width)  # Top right corner below cut
p4 = (box_width - cut_width, tile_length)  # Right cut point at top
p5 = (cut_width, tile_length)  # Left cut point at top
p6 = (0, tile_length - cut_width)  # Top left corner below cut

# Build the sketch
result = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3, p4, p5, p6])
    .close()
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("ToT.stl")