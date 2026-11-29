from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1.49973 units and a width of 0.16071 units, and add semi-circular ends to it.
result = (cq.Workplane("XY")
          .rect(1.49973, 0.16071)
          .fillet(0.080357)
          )

# Step 2: Extrude the sketch with semi-circular ends by 0.05357 units to create the base plate of the corner brace plate connector.
result = result.extrude(0.05357)

# Step 3: Create two holes with a diameter of 0.080357 units, positioning each hole near the center of one of the semi-circular ends of the extruded plate.
result = (result.faces("<Z")
          .workplane()
          .pushPoints([(0.749865, 0.080357), (-0.749865, 0.080357)])
          .hole(0.0401785)
          )

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")