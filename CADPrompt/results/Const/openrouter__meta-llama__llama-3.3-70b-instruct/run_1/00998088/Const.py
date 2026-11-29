from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 1.5
width = 0.413793
height = 0

# Step 2: Extrude the rectangular base plate to the specified height.
height = 0.031034
base_plate = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 3: Calculate the dimensions for the small rectangles.
small_length = (length - 1.28276) / 2
small_width = width - 0.31034

# Step 4: Draw two sketches of the small rectangles with calculated dimensions.
small_rect1 = cq.Workplane("XY").rect(small_length, small_width)
small_rect2 = cq.Workplane("XY").rect(small_length, small_width)

# Step 5: Round the edges of the small rectangles at two corners corresponding to the longer edge.
fillet_radius = 0.025
rounded_edges = 2
small_rect1 = small_rect1.extrude(height).fillet(fillet_radius)
small_rect2 = small_rect2.extrude(height).fillet(fillet_radius)

# Step 6: Negatively extrude the small rectangle sketches to create cutouts.
cutout_height = -height
cutout1 = small_rect1.translate((-(length/2 - small_length/2), 0, 0))
cutout2 = small_rect2.translate(((length/2 - small_length/2), 0, 0))

# Combine the base plate and cutouts.
result = base_plate.cut(cutout1).cut(cutout2)

# Export the result as an STL file.
result.val().exportStl("Const.stl")