from cadquery import cq

# Step 1: Create a sketch of a long rectangle with a length of 0.848067 units and a width of 0.197368 units, replacing the ends with two circles of diameters 0.157782 units and 0.196626 units respectively.
result = (cq.Sketch()
           .rect(0.848067, 0.197368)
           .vertices()
           .fillet(0.157782/2)
           .fillet(0.196626/2))

# Step 2: Extrude the sketch to form the basic shape of the wrench with a specified thickness.
result = (cq.Workplane('XY').placeSketch(result)
           .extrude(0.1))  # Assuming a thickness of 0.1 units

# Step 3: Create two circular holes within the two circular ends of the wrench, one with a diameter of 0.094737 units in the smaller circle and another with the same diameter in the larger circle.
result = (result.faces('>Z').workplane()
           .hole(0.094737/2, 0.157782/2 + 0.848067/2))
result = (result.faces('<Z').workplane()
           .hole(0.094737/2, 0.196626/2 + 0.848067/2))

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")