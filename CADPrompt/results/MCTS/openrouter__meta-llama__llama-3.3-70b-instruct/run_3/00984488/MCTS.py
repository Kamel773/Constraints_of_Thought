from cadquery import cq

# Step 1: Sketch a square with a length and width of 0.86802 units on the X-Y plane.
result = cq.Workplane("XY").rect(0.86802, 0.86802)

# Step 2: Extrude the square to a height of 0.152284 units.
result = result.extrude(0.152284)

# Step 3: Fillet the top edge of the extruded square with a smaller radius to avoid the BRep_API error.
result = result.faces("<Z").fillet(0.1)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")