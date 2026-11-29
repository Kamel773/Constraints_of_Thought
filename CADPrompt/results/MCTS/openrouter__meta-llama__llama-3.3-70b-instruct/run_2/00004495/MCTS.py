from cadquery import cq

# Create a sketch of two concentric circles representing the outer and inner diameters of the hollow cylinder.
result = (cq.Workplane("XY")
           .circle(0.42857).circle(0.267857)
           .extrude(0.75)
           )

# Position the hollow cylinder at the desired coordinates to complete the CAD model.
result = result.translate((0, 0, 0))

# Export the result to an STL file
result.val().exportStl("MCTS.stl")