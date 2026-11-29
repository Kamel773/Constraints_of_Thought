import cadquery as cq

# Parameters
tile_length = 0.043025  # Along X
box_width = 0.985934    # Along Y
extrude_height = 1.39258

# For top edge and corner cuts
final_top_edge = tile_length - 1.19693  # This will be negative, indicating the top edge is fully cut away and more
cut_width = (box_width - 0.563939) / 2  # Distance from each side for the cut

# Calculate corner points for irregular hexagon (drawing clockwise from bottom-left)
# Rectangle base points
bl = (0, 0)  # bottom left
br = (tile_length, 0)  # bottom right
tl = (0, box_width)  # top left
tr = (tile_length, box_width)  # top right

# The cuts remove the top corners. The new hexagon has these vertices:
# 1. Bottom Left
# 2. Bottom Right
# 3. Top Right, shifted in by cut_width
# 4. Top edge right point (distance final_top_edge from previous)
# 5. Top Left, shifted in by cut_width
# 6. Top edge left point (distance final_top_edge from previous)

# But since final_top_edge is negative, the hexagon collapses to a quadrilateral. But let's follow the description:

# Calculate actual points
p1 = (0, 0)  # bottom left
p2 = (tile_length, 0)  # bottom right
p3 = (tile_length - cut_width, box_width)  # top right after cut
p4 = (cut_width, box_width)  # top left after cut

# The description suggests the top edge length is tile_length - 1.19693. Since tile_length = 0.043025 < 1.19693,
# the top edge would have negative length. This is not possible. Let's assume the intent is to cut off the top
# corners such that the TOP EDGE is of length 0.043025 - 1.19693, which results in zero or negative value.
# This would mean the cuts extend past each other and the shape would degenerate. We'll interpret the cut width as specified,
# but only cut in as far as the rectangle allows, resulting in a trapezoid (degenerate hexagon).

# So, the two cuts from each side at the top will meet in the middle.

# Let's define the intersection point at the top:
if cut_width * 2 > tile_length:
    # The two cuts overlap or meet, so the top edge collapses to a point (degenerate hexagon, a triangle)
    top_mid = (tile_length / 2, box_width)  # Use the midpoint
    points = [p1, p2, p3, top_mid, p4]
else:
    # There is still a top edge
    top_left = (cut_width, box_width)
    top_right = (tile_length - cut_width, box_width)
    points = [p1, p2, top_right, top_left]

# Build the 2D profile
profile = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

# Extrude
result = profile.extrude(extrude_height)

# Export as STL
result.val().exportStl("MCTS.stl")