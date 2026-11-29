from cadquery import cq

# Step 1: Sketch a rectangle with dimensions of length 1.09115 units and width 1.5 units on the X-Y plane.
result = cq.Workplane("XY").rect(1.09115, 1.5)

# Step 2: Extrude the sketched rectangle to a height of 0.361568 units to form the rectangular block.
result = result.extrude(0.361568)

# Step 3: Sketch a circle with a diameter of 0.427203 units at the center of the top face of the rectangular block.
result = result.faces("+Z").workplane().circle(0.427203/2).extrude(0.271176)

# Export the result as an STL file
result.val().exportStl("MCTS.stl")