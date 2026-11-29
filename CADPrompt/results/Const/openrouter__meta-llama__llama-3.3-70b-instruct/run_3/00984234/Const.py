from cadquery import cq

# Step 1: Create a rectangular sketch with specified dimensions.
length = 0.982759
width = 0.124138
sketch = cq.Sketch()
sketch.rect(length, width)

# Step 2: Cut out two small rectangles from the bottom left and right corners.
small_length = 0.444828
small_width = 0.124138
sketch.rect(small_length, small_width, (0, 0))  # Bottom left corner
sketch.rect(small_length, small_width, (length - small_length, 0))  # Bottom right corner

# Step 3: Extrude the sketch to form the 3D object with specified height.
height = 0.827586
obj = sketch.extrude(height)

# Step 4: Translate the object to center it properly with respect to its width.
obj = obj.translate((0, 0, -width/2))

# Step 5: Adjust the object's height by the specified amount.
adjusted_height = height + 0.077586
obj = obj.translate((0, 0, adjusted_height))

# Export the object as an STL file.
obj.val().exportStl("Const.stl")