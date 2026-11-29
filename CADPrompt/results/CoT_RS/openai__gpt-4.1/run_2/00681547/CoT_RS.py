import cadquery as cq

# Dimensions
length = 0.043025        # x direction
width = 0.985934         # y direction
extrude_height = 1.39258

# Top edge length after cuts
remaining_top_length = length - 1.19693
# This is likely negative, but as per instructions, we use it as given

# Each cut width from side edges
cut_width = (width - 0.563939) / 2

# Define the six points of the irregular hexagon (starting from bottom-left, CCW)
p0 = (0, 0)                                      # bottom-left
p1 = (0, width)                                  # top-left
p2 = (cut_width, width)                          # start of top-left cut
p3 = (cut_width + remaining_top_length, width)   # end of top edge (after both cuts)
p4 = (width, width)                              # top-right
p5 = (width, 0)                                  # bottom-right

# But we want to cut off the top corners, so the correct sequence is:
# 1. Start at bottom-left (0,0)
# 2. Move up left edge to (0, width - cut_width)
# 3. Move diagonally to (cut_width, width)
# 4. Move along top edge to (width - cut_width, width)
# 5. Move diagonally down to (width, width - cut_width)
# 6. Move down right edge to (width, 0)
# 7. Close at (0,0)

# But as per the description, the cuts are only on the top, so we define:
# - left cut: starts at (0, width), ends at (cut_width, width)
# - top edge: from (cut_width, width) to (cut_width + remaining_top_length, width)
# - right cut: from (cut_width + remaining_top_length, width) to (width, width)
#
# Points in order:
# 1. (0,0)
# 2. (0, width)
# 3. (cut_width, width)
# 4. (cut_width + remaining_top_length, width)
# 5. (width, width)
# 6. (width, 0)

points = [
    (0, 0),
    (0, width),
    (cut_width, width),
    (cut_width + remaining_top_length, width),
    (width, width),
    (width, 0),
]

# Create hexagonal tile
result = (
    cq.Workplane("XY")
      .polyline(points)
      .close()
      .extrude(extrude_height)
)

result.val().exportStl("CoT_RS.stl")