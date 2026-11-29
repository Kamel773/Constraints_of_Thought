from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions and extrude it to a certain height.
length = 0.231564
width = 0.028954
height = 0.926255
result = cq.Workplane('XY').rect(length, width).extrude(height)

# Step 2: Sketch a smaller rectangle inside the original rectangle with dimensions approximately 1/4th the size of the first rectangle.
small_length = 0.12897
small_width =0.479215 / 4  # Approximation to fit within the original rectangle
small_height =0.231564

# Step 3: Position the smaller rectangle at the bottom of the original object with a small space between them.
small_rect = cq.Workplane('XY').rect(small_length, small_width).translate((0, (width - small_width)/2, height - small_height - 0.005463))

# Step 4: Negatively extrude the smaller rectangle to create a rectangular hole in the original object.
small_hole = small_rect.extrude(-small_height)

# Step 5: Cut the hole from the original object
part = result.cut(small_hole)

# Adjust the position of the entire part by translating it to achieve the desired placement and create the final solid object.
final_part = part.translate((-0.050509,0.014477, 0.286873))

# Save the final part as an STL file
final_part.val().exportStl('Const.stl')