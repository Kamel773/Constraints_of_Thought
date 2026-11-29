from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.21429 units and a width of 0.75 units as the base shape for the object.
result = cq.Workplane("XY").rect(0.21429, 0.75)

# Step 2: Extrude the sketched rectangle to a height of 0.21429 units to create the 3D rectangular body.
result = result.extrude(0.21429)

# Step 3: Create two cylindrical holes with a diameter of 0.05371 units, positioning them close to each end of the rectangle with a padding of 0.048699 units from the edges of the rectangle to the center of the holes.
result = (result
     .faces("<Z").workplane().center(0.048699 + 0.05371/2, 0).hole(0.05371/2)
     .faces("<Z").workplane().center(0.21429 - 0.048699 - 0.05371/2, 0).hole(0.05371/2)
)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")