from cadquery import cq

# Step 1: Sketch a U-shaped rectangle with dimensions 0.75 units in length and 0.199115 units in width on the X-Y plane.
result = (cq.Workplane("XY")
             .rect(0.75, 0.199115)
             .extrude(0.165929)
             # Fillet the edges of the U-shaped object
             .edges("<Z").fillet(0.01)
           )

# Step 3: Create two square sketches at the bottom left and bottom right corners of the U-shaped object with dimensions 0.126106 units by 0.225664 units, ensuring slight overlap with the corners.
square1 = (cq.Workplane("XY")
             .rect(0.126106, 0.225664)
             .extrude(0.165929)
             .translate((0, -0.199115/2 + 0.225664/2, 0))
           )

square2 = (cq.Workplane("XY")
             .rect(0.126106, 0.225664)
             .extrude(0.165929)
             .translate((0.75 - 0.126106, -0.199115/2 + 0.225664/2, 0))
           )

# Step 4: Combine the U-shaped object and the two square sketches
result = result.union(square1).union(square2)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")