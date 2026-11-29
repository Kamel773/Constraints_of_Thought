import cadquery as cq

# Parameters
tile_length = 0.043025  # Y direction (length)
tile_width = 0.985934   # X direction (width)
extrude_height = 1.39258

top_edge_length = tile_length - 1.19693
# If this is negative, the top edge will be a point or line
cut_width = (tile_width - 0.563939) / 2.0

# Calculate the coordinates of the hexagon in the XY plane,
# with origin at bottom left corner of the rectangle
# Rectangle corners:
# (0,0) ----------- (tile_width, 0)
#    |                 |
# (0,tile_length) (tile_width, tile_length)

# The two top corners (left and right) are cut off by 'cut_width' from the sides,
# and the new top edge length is 'top_edge_length'.
# So, the top cut points are at:
# Left cut: (cut_width, tile_length)
# Right cut: (tile_width - cut_width, tile_length)

# The top edge is between (cut_width, tile_length) and (tile_width - cut_width, tile_length)

points = [
    (0, 0),  # Bottom left
    (tile_width, 0),  # Bottom right
    (tile_width, tile_length),  # Top right corner before cut
    (tile_width - cut_width, tile_length),  # Right cut point
    (cut_width, tile_length),  # Left cut point
    (0, tile_length),  # Top left corner before cut
]

# Remove the original top right and top left corners, substitute with cut points
hex_points = [
    (0, 0),  # Bottom left
    (tile_width, 0),  # Bottom right
    (tile_width - cut_width, tile_length),  # Top right after cut
    (cut_width, tile_length),  # Top left after cut
    (0, tile_length),  # Top left before cut (not needed)
    (0, 0),  # Close the loop
]

# Actually, to form an irregular hexagon, let's define in order:
# 1. Bottom left (0,0)
# 2. Bottom right (tile_width, 0)
# 3. Right cut (tile_width - cut_width, tile_length)
# 4. Left cut (cut_width, tile_length)
# 5. Back to bottom left

hex_points = [
    (0, 0),  # Bottom left
    (tile_width, 0),  # Bottom right
    (tile_width, tile_length - cut_width),  # Right upper corner before cut (not used)
    (tile_width - cut_width, tile_length),  # Right cut
    (cut_width, tile_length),  # Left cut
    (0, tile_length),  # Top left before cut (not used)
]

# The correct order:
# 1. Bottom left (0,0)
# 2. Bottom right (tile_width,0)
# 3. Right cut (tile_width - cut_width, tile_length)
# 4. Left cut (cut_width, tile_length)
# 5. Top left (0, tile_length)
# 6. Bottom left (0,0) to close
hex_points = [
    (0, 0),
    (tile_width, 0),
    (tile_width - cut_width, tile_length),
    (cut_width, tile_length),
    (0, tile_length),
    (0, 0)
]

# Build the hexagonal face
result = (
    cq.Workplane("XY")
    .polyline(hex_points)
    .close()
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")