import cadquery as cq

# Parameters
tile_length = 0.043025  # along Y (height)
tile_width = 0.985934   # along X (width)
extrude_height = 1.39258

top_edge_length = tile_length - 1.19693  # length of the new top edge
top_edge_length = max(0, top_edge_length)  # prevent negative

# The horizontal trim distance from each side
cut_width = (tile_width - 0.563939) / 2

# Rectangle's bottom left at (0,0), width along X, length along Y
# Define the 6 points of the irregular hexagon
p0 = (0, 0)                                      # Bottom left
p1 = (tile_width, 0)                             # Bottom right
p2 = (tile_width, tile_length)                   # Top right
p3 = (0, tile_length)                            # Top left

# Now, trim the top corners
# The new top edge is centered, so its endpoints are:
x_left = cut_width
x_right = tile_width - cut_width
y_top = tile_length
# The new top edge's Y position is still at y_top (original top), but its X extents are reduced
# However, the top edge must be top_edge_length long and centered horizontally
# But as per the instructions, the cuts are made so that the horizontal distance from the side is cut_width, and the new top edge length is top_edge_length
# But the problem is, if top_edge_length <= 0, the top edge collapses to a point, but we clamp to zero above.
# The endpoints of the new top edge
center_x = tile_width / 2
half_top_edge = top_edge_length / 2
x_top_left = center_x - half_top_edge
x_top_right = center_x + half_top_edge
# But these must be at least within [x_left, x_right]
x_top_left = max(x_top_left, x_left)
x_top_right = min(x_top_right, x_right)

# If no top edge, don't add it twice
def get_points():
    pts = [
        (0, 0),                         # p0: Bottom left
        (tile_width, 0),                # p1: Bottom right
        (tile_width, tile_length)       # p2: Top right corner (to be trimmed)
    ]
    if x_top_right > x_top_left:
        pts.append((x_top_right, y_top))  # p3: Right edge of new top
        pts.append((x_top_left, y_top))   # p4: Left edge of new top
    else:
        # If top edge collapsed, just add the point at center
        pts.append((center_x, y_top))
    pts.append((0, tile_length))       # p5: Top left corner (to be trimmed)
    return pts

points = get_points()

# Create the 2D profile
profile = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Extrude
result = profile.extrude(extrude_height)

# Export STL
result.val().exportStl("MCTS.stl")