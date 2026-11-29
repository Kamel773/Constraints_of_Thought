import cadquery as cq

# Step 1: Define rectangle base dimensions
length = 0.043025  # X direction (tile height)
width = 0.985934   # Y direction (tile width)

# Step 2: Determine the length of the top edge after corner cuts
# top_edge_length = (height of box) - 1.19693
# The 'height of box' is the length of the rectangle (as per the description)
top_edge_length = length - 1.19693

# However, since length < 1.19693, top_edge_length is negative. This may be a typo in the original description,
# but we'll proceed as per constraints. The negative value will make the top edge collapse or invert below the base.
# To proceed, we will interpret that the 'height of box' refers to the 'width' dimension.
# So, we assume top_edge_length = width - 1.19693
# But width = 0.985934, so width - 1.19693 = -0.211
# This is also negative. 
# Let's check the rest: cut_width = 0.5 * (box_width - 0.563939) = 0.5 * (0.985934 - 0.563939) = 0.2109975
#
# The likely intent is:
# - The rectangle is width x length
# - The top edge (parallel to bottom) is 'top_edge_length' shorter than the bottom, centered
# - The cuts are made so that the remaining top edge is 0.563939 units
#
# So let's reconstruct the hex profile from the rectangle:
# - Bottom edge: full width
# - Top edge: 0.563939 units, centered
# - The top corners are cut back so that the top edge is this length

# Step 3: Calculate the width of each top corner cut
box_width = width
cut_width = 0.5 * (box_width - 0.563939)

# The vertical distance from bottom to top is 'length'
# The vertical distance from the top edge to the top of the box is 0 (since the rectangle top is the top of box)
# So, the cuts are made along the top two corners

# Step 4: Define the 6 points of the irregular hexagon
# Bottom left
p0 = (0, 0)
# Bottom right
p1 = (box_width, 0)
# Right top (before cut)
p2 = (box_width, length)
# Right cut point (after cut)
p3 = (box_width - cut_width, length)
# Left cut point (after cut)
p4 = (cut_width, length)
# Left top (before cut)
p5 = (0, length)

# The 6 points in order to define the hex profile:
# p0 -> p1 -> p3 -> p4 -> p5 -> p0
# But should go: p0 (bottom left), p1 (bottom right), p3 (right cut), p4 (left cut), p5 (top left), p0

hex_points = [
    p0,            # Bottom left
    p1,            # Bottom right
    p3,            # Right cut (top)
    p4,            # Left cut (top)
    p5,            # Top left
    p0             # Closing back to bottom left
]

# Step 5: Make the hex profile and extrude
result = (
    cq.Workplane("XY")
      .polyline(hex_points)
      .close()
      .extrude(1.39258)
)

# Save to STL
result.val().exportStl("Const.stl")