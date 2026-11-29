from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 1.5
width = 0.413793
height = 0.03134
base_plate = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Calculate dimensions for the small rectangles.
small_length = (length - 1.28276) / 2
small_width = width - 0.31034

# Step 3: Create sketches of two small rectangles with calculated dimensions.
small_rectangle1 = cq.Workplane("XY").rect(small_length, small_width).extrude(height)
small_rectangle2 = cq.Workplane("XY").rect(small_length, small_width).extrude(height)

# Step 4: Round the edges of the small rectangles at two corners corresponding to the longer edge.
fillet_radius = 0.025
small_rectangle1 = small_rectangle1.fillet(fillet_radius)
small_rectangle2 = small_rectangle2.fillet(fillet_radius)

# Step 5: Negatively extrude the small rectangle sketches to create cutouts.
cutout_height = height
small_cutout1 = small_rectangle1
small_cutout2 = small_rectangle2

# Step 6: Ensure the cutouts are symmetrically placed and aligned with the edges of the main rectangle.
cutout1_x = (length - small_length) / 2
cutout1_y = 0
cutout2_x = (length - small_length) / 2 + small_length
cutout2_y = 0
small_cutout1 = small_cutout1.translate((cutout1_x, cutout1_y, 0))
small_cutout2 = small_cutout2.translate((cutout2_x, cutout2_y, 0))

# Assemble all steps into a coherent and valid CadQuery Python script.
result = base_plate.cut(small_cutout1).cut(small_cutout2)
result.val().exportStl("Const.stl")