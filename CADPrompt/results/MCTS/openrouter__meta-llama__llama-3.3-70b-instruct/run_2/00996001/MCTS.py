from cadquery import cq

# Create a 'U'-shaped sketch
result = (cq.Sketch()
         .rect(0.083333, 0.475)
         .vertices()
         .fillet(0.025)
         .wires()
          + cq.Sketch().rect(0.416667, 0.475).wires()  # Use '+' instead of '.add()'
          )

# Extrude the 'U'-shaped sketch to a height of 0.475 units
result = (cq.Workplane("XY")
         .placeSketch(result)
         .extrude(0.475)
          )

# Create a small circular hole with a diameter of 0.1375 units at the center of the horizontal surface of the table
result = (result
         .faces("<Z")
         .workplane(centerOption="CenterOfMass")
         .hole(0.06875)
          )

# Save the output as an STL file
result.val().exportStl("MCTS.stl")