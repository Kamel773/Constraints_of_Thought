from cadquery import cq

# Step 1: Sketch a square with a length of 0.74999 units and a width of 0.73843 units.
result = cq.Workplane("XY").rect(0.74999, 0.73843).extrude(0.11078)

# Step 2: Fillet the edges of the square sketch with a radius of 0.038 units to create a rounded square shape.
result = result.faces("<Z").fillet(0.038)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")