import cadquery as cq; result = (cq.Workplane("XY")
    # Draw two rectangles with specific dimensions
    .rect(0.46077, 0.75)
    # Extrude the sketch to create the 3D object
    .extrude(0.048077)
    # Create an obtuse angle between the rectangles
    .union(cq.Workplane("XY")
             .rect(0.46077, 0.75)
             # Rotate the second rectangle to create an obtuse angle
             .rotate((0, 0, 0), (0, 0, 1), 120)
             # Position the second rectangle
             .translate((0.230385, 0, 0))
             # Extrude the second rectangle
             .extrude(0.048077))
    # Simulate the spine of the book with one connected edge
    .intersect(cq.Workplane("XY")
               # Create a larger rectangle to intersect with the two rectangles
               .rect(0.46077 + 0.01, 0.75 + 0.01)
               # Extrude the larger rectangle
               .extrude(0.096154))
    ); result.val().exportStl("MCTS_with_Const.stl")