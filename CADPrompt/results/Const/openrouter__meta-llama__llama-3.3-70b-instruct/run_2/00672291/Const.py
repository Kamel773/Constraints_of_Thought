from cadquery import cq

# Step 1: Create a sketch of an L shape for the main body of the bracket.
main_body_sketch = cq.Sketch()
main_body_sketch.rect(0.75, 0.015)
main_body_sketch.rect(0, 0, 0.15, 0.015)

# Step 2: Define the dimensions of the top extension of the bracket.
top_extension_width = 0.15
top_extension_height = 0.015

# Step 3: Extrude the L-shaped sketch to form the 3D main body of the bracket.
main_body = main_body_sketch.extrude(0.3)

# Step 4: Create the top extension by extruding a rectangle with the specified dimensions.
top_extension_sketch = cq.Sketch()
top_extension_sketch.rect(top_extension_width, top_extension_height)
top_extension = top_extension_sketch.extrude(top_extension_height)

# Step 5: Align the top extension with the main body of the bracket.
top_extension = top_extension.translate((0.75 - top_extension_width, 0, 0.3 - top_extension_height))

# Step 6: Combine the main body and the top extension to form the final L-shaped bracket.
combined_bracket = main_body.union(top_extension)

# Export the combined bracket as an STL file.
combined_bracket.val().exportStl("Const.stl")