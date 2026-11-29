from cadquery import cq

# Step 1: Create a rectangular base with specified dimensions.
rect = cq.Workplane("XY").rect(0.043025, 0.985934)

# Step 2 & 3: Calculate the target top edge length after cutting corners and determine the width of each cut from the side edges.
height = 1.39258  # This will be used later for extrusion, but we need it here for calculations
length = 0.043025
width = 0.985934
top_edge_length = height - 1.19693
cut_width = (width - 0.563939) / 2

# Step 4: Cut off the top two corners to form an irregular hexagon.
# First, create the rectangle, then cut out the corners
hexagon = (
    rect
   .vertices()
   .fillet(0.01)  # Use a small fillet radius instead of 0
)

# Create the cuts and subtract them from the rectangle
cut1 = cq.Workplane("XY").rect(cut_width, cut_width).translate((0, width/2))
hexagon = hexagon.cut(cut1)

# Repeat the same process for the second cut
# Note that we need to mirror the cut along the Y-axis to get the correct position
cut2 = cq.Workplane("XY").rect(cut_width, cut_width).translate((length - cut_width, width/2))
hexagon = hexagon.cut(cut2)

# Step 5: Extrude the hexagonal sketch to form the 3D tile.
result = (
    hexagon
   .extrude(height)
)

# Export the result as an STL file
result.val().exportStl("Const.stl")