from cadquery import cq

# Step 1: Sketch the pentagonal shape
pentagon = (cq.Sketch()
            .rect(0.477273, 0.2727275)
            .add(cq.Sketch()
                 .rect(0.204545, 0.204545)
                 .translate((0.136364, 0.0681818)))  # Corrected translation
              )

# Step 2: Extrude the pentagonal shape to form a pentagonal prism
prism = (cq.Workplane("XY")
         .placeSketch(pentagon)
         .extrude(0.75)
           )

# Save the output as an STL file
prism.val().exportStl("MCTS.stl")