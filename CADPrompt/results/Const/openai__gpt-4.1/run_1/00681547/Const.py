import cadquery as cq

# Step 1: Define rectangle dimensions
length = 0.043025
width = 0.985934

# Step 3: Calculate the remaining top edge length after cuts
new_top_edge_length = width - 1.19693  # As per step 3

# Step 4: Calculate diagonal cut width
cut_width = (width - 0.563939) / 2

# Step 2 & 5: Define the 6 points of the irregular hexagon
# Bottom left
p0 = (0, 0)
# Bottom right
p1 = (length, 0)
# Top right corner after cut
p2 = (length, width)
# Cut point on top right edge
p3 = (length - cut_width, width - cut_width)
# Cut point on top left edge
p4 = (cut_width, width - cut_width)
# Top left corner after cut
p5 = (0, width)

# The sequence of points should trace the perimeter in order
# However, after the cuts, the top edge is between p4 and p3
# So, the correct ordered point list is:
# p0 -> p1 -> p2 -> p3 -> p4 -> p5
points = [p0, p1, p2, p3, p4, p5]

# Step 6: Extrude the sketch to the required thickness
extrude_height = 1.39258

# Build the profile and extrude
result = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("Const.stl")