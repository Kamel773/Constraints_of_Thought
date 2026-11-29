from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 1.5
width = 0.413793
height = 0.031034
main_rect = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Calculate dimensions for the small rectangles.
small_length = (length - 1.28276) / 2
small_width = width - 0.31034

# Step 3: Draw two sketches of small rectangles with calculated dimensions.
small_rect1 = cq.Workplane("XY").rect(small_length, small_width).extrude(height)
small_rect2 = cq.Workplane("XY").rect(small_length, small_width).extrude(height)

# Step 4: Round the edges of the small rectangles at two corners corresponding to the longer edge.
fillet_radius = 0.025
rounded_rect1 = small_rect1.fillet(fillet_radius)
rounded_rect2 = small_rect2.fillet(fillet_radius)

# Step 5: Negatively extrude the small rectangle sketches to create cutouts.
# No need to extrude here because we already have solids from Step 3.

# Step 6: Align the cutouts with the edges of the main rectangle.
result = main_rect.cut(rounded_rect1.translate((length/2 - small_length/2 - 0.025, 0, 0)))
result = result.cut(rounded_rect2.translate((-length/2 + small_length/2 + 0.025, 0, 0)))

# Export the result as an STL file.
result.val().exportStl("Const.stl")