from cadquery import cq

# Step 1: Sketch a U-shaped, rectangular profile with dimensions 0.75 units in length and 0.199115 units in width on the X-Y plane.
U_shaped_sketch = (cq.Workplane("XY")
                     .rect(0.75, 0.199115)
                     .extrude(0.165929))

# Step 3: Create two square sketches with dimensions of 0.126106 units by 0.225664 units at the bottom left and bottom right corners of the U-shaped object,
# ensuring slight overlaps with the corners.
square_sketch_left = (cq.Workplane("XY")
                       .moveTo(-0.375, -0.0995575)
                       .rect(0.126106, 0.225664)
                       .extrude(0.165929))
square_sketch_right = (cq.Workplane("XY")
                         .moveTo(0.375 - 0.126106, -0.0995575)
                         .rect(0.126106, 0.225664)
                         .extrude(0.165929))

# Combine all the sketches into a single object
result = U_shaped_sketch.union(square_sketch_left).union(square_sketch_right)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")