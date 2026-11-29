import cadquery as cq

# Parameters
length = 0.043025  # Y axis (height)
width = 0.985934   # X axis
extrude_height = 1.39258
final_top_edge_length = length - 1.19693
final_top_edge_length = max(final_top_edge_length, 0)  # Prevent negative length
cut_width = (width - 0.563939) / 2

# Rectangle corners (starting at bottom left, CCW)
p0 = (0, 0)
p1 = (width, 0)
p2 = (width, length)
p3 = (0, length)

# Define cut points on the top edge
top_left_cut_x = cut_width
# Top left cut point
top_left = (top_left_cut_x, length)
top_right_cut_x = width - cut_width
# Top right cut point
top_right = (top_right_cut_x, length)

# Build the irregular hexagon (start at bottom left, CCW):
# 1. Bottom left
# 2. Bottom right
# 3. Top right corner (before cut)
# 4. Top right cut point
# 5. Top left cut point
# 6. Top left corner (before cut)
pts = [
    (0, 0),                         # p0: bottom left
    (width, 0),                     # p1: bottom right
    (width, length),                # p2: top right
    (top_right_cut_x, length),      # top right cut
    (top_left_cut_x, length),       # top left cut
    (0, length)                     # p3: top left
]

# Remove the sharp corners for the cut: skip p2 and p3; connect via cut points
poly_pts = [pts[0], pts[1], pts[2], pts[3], pts[4], pts[5]]

# But we want to skip p2 and p5 (the original corners) and go through the cut points
final_pts = [
    (0, 0),
    (width, 0),
    (width, length),                # Move to top right corner
    (top_right_cut_x, length),      # Cut inwards
    (top_left_cut_x, length),       # Move along top edge
    (0, length)                     # Return to top left
]
# Remove the sharp corners and connect via top edge
final_pts = [
    (0, 0),                         # bottom left
    (width, 0),                     # bottom right
    (width, length),                # top right original corner
    (top_right_cut_x, length),      # top right cut
    (top_left_cut_x, length),       # top left cut
    (0, length)                     # top left original corner
]
# But we do not want to pass through the original corners after the cut, so skip (width, length) and (0, length)
final_pts = [
    (0, 0),                         # bottom left
    (width, 0),                     # bottom right
    (width, length - 0),            # top right corner (for profile closure)
    (top_right_cut_x, length),      # top right cut
    (top_left_cut_x, length),       # top left cut
    (0, length)                     # top left corner
]
# Actually, the correct profile is:
profile_pts = [
    (0, 0),                         # bottom left
    (width, 0),                     # bottom right
    (width, length),                # top right original corner
    (top_right_cut_x, length),      # top right cut
    (top_left_cut_x, length),       # top left cut
    (0, length),                    # top left original corner
]

# But to form the correct shape, we want to go from bottom left, bottom right, top right cut, top left cut, then top left, then close
final_profile = [
    (0, 0),
    (width, 0),
    (top_right_cut_x, length),
    (top_left_cut_x, length),
    (0, length)
]

# Make the polygon and extrude
result = (
    cq.Workplane("XY")
    .polyline(final_profile)
    .close()
    .extrude(extrude_height)
)

result.val().exportStl("MCTS_with_CoT.stl")