from cadquery import cq

# Step 1: Sketch a rectangle with outer dimensions of 0.1875 units by 0.1875 units and inner dimensions of 0.159375 units by 0.159375 units,
# accounting for the internal padding of 0.014063 units on all sides.
result = (cq.Workplane("XY")
             .rect(0.1875, 0.1875)
             .extrude(0.75)
             .faces("<Z")
             .rect(0.159375, 0.159375)
             .cutThruAll()
             )

# Step 2: Extrude the sketched rectangle to a height of 0.75 units to create the three-dimensional pipe shape.
# This step is already included in the above code.

# Step 3: Rotate the extruded pipe 90 degrees around the x-axis to achieve the desired orientation.
result = result.rotate((1, 0, 0), (0, 0, 0), 90)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")