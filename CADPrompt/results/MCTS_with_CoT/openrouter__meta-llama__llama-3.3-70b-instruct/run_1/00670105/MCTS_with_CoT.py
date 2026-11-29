import cadquery as cq
result = (cq.Workplane("XY")
         # Create a face for the rectangular lower part of the pentagon with specified dimensions.
        .rect(0.477273, 0.2727275)
         # Add the triangular top part of the pentagon.
        .add(cq.Workplane("XY")
             .moveTo(0.204545/2, 0.2727275)
             .lineTo(-0.204545/2, 0.2727275)
             .lineTo(0, 0.2727275 + 0.2)
             .close())
         # Extrude the pentagonal shape to create a pentagonal prism with a width of 0.75 units.
        .extrude(0.75))
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl").
result.val().exportStl("MCTS_with_CoT.stl")