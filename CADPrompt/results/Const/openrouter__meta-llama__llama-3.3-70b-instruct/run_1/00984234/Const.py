from cadquery import cq

# Step 1: Create a rectangular sketch with specified dimensions.
length = 0.982759
width = 0.124138
main_rect = cq.Workplane("XY").rect(length, width).extrude(1)

# Step 2: Cut out two small rectangles from the bottom left and bottom right corners.
small_length = 0.444828
small_width = 0.124138
small_rect1 = cq.Workplane("XY").rect(small_length, small_width).translate((0, -width/2)).extrude(1)
small_rect2 = cq.Workplane("XY").rect(small_length, small_width).translate((length - small_length, -width/2)).extrude(1)
main_rect = main_rect.cut(small_rect1).cut(small_rect2)

# Step 3: Extrude the sketch to form the 3D object with specified height.
height = 0.827586
result = main_rect

# Step 4: Adjust the final object's position to center it properly with respect to its width.
result = result.translate((0, 0, -height/2))

# Step 5: Adjust the final object's height by the specified amount.
height_adjustment = 0.077586
result = result.translate((0, 0, height_adjustment))

# Save the result as an STL file.
result.val().exportStl("Const.stl")