import cadquery as cq

# Parameters
tile_length = 0.043025  # along X (short side)
tile_width = 0.985934   # along Y (long side)
extrude_height = 1.39258

top_edge_length = tile_length - 1.19693  # result may be negative
side_cut_width = (tile_width - 0.563939) / 2

# Ensure top_edge_length is not negative, but follow spec as given
# The top rectangle edge is reduced by 1.19693 units, which is much larger than tile_length
# This means the two top corners will be cut so deep that the top edge may vanish or become negative
# We'll implement as per description

# Rectangle origin at (0, 0), width along Y, length along X
# Define the 6 points of the irregular hexagon in order
# Start from bottom-left, move CCW
#
# p0: (0, 0) - bottom left
# p1: (tile_length, 0) - bottom right
# p2: (tile_length, tile_width - side_cut_width) - right vertical up to cut start
# p3: (tile_length - top_edge_length/2, tile_width) - right cut point
# p4: (top_edge_length/2, tile_width) - left cut point
# p5: (0, tile_width - side_cut_width) - left vertical up to cut start

p0 = (0, 0)
p1 = (tile_length, 0)
p2 = (tile_length, tile_width - side_cut_width)
p3 = (tile_length - top_edge_length/2, tile_width)
p4 = (top_edge_length/2, tile_width)
p5 = (0, tile_width - side_cut_width)

# Build the profile and extrude
result = (
    cq.Workplane("XY")
      .polyline([p0, p1, p2, p3, p4, p5])
      .close()
      .extrude(extrude_height)
)

# Export
result.val().exportStl("CoT.stl")