from cadquery import cq

# Step 1 & 3: Sketch the top profile of the object
result = (cq.Workplane("XY")
             # Draw the square with the specified dimensions
           .rect(1.1056, 1.22951)
             # Add two small rectangles to the left and right edges of the square
           .rect(0.368852, 1.76342).translate((0.5528, 0))
           .rect(0.368852, 1.76342).translate((-0.5528, 0))
             )

# Step 2: Extrude the completed sketch to a depth of 0.122951 units
result = result.extrude(0.122951)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")