from cadquery import cq

# Step 1: Create a sketch of a long rectangle with a length of 0.848067 units and a width of 0.197368 units,
# replacing the ends with two circles of diameters 0.157782 units and 0.196626 units.
result = (cq.Workplane("XY")
        .rect(0.848067, 0.197368)
        .vertices()
        .fillet(0.157782/2)
        .vertices()
        .fillet(0.196626/2)
         )

# Step 2: Extrude the sketch to form the basic shape of the wrench, ensuring the resulting object has a thickness that allows for subsequent hole creation.
result = result.extrude(0.1)

# Step 3: Create two circular holes within the two circular ends of the wrench object, with the smaller circle hole having a diameter of 0.094737 units and the larger circle hole also having a diameter of 0.094737 units.
result = (result
      .faces("<Z")
      .hole(0.094737/2)
      .faces(">Z")
      .hole(0.094737/2)
       )

# Step 4: Position the wrench object in a standard orientation to prepare it for final inspection and output as a 3D model.
result = result.val().exportStl("MCTS.stl")