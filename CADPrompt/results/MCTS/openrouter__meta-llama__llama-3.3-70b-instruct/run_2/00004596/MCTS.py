from cadquery import cq

# Create a sketch of two concentric circles representing the outer and inner diameters of the cylinder.
result = (cq.Workplane("XY")
           .circle(0.375).circle(0.15625)
           .extrude(1.5)
           )

# Position the hollow cylinder to be oriented horizontally along the specified axis.
result = result.rotate((0,0,0), (1,0,0), 90)

# Export the result to an STL file
result.val().exportStl("MCTS.stl")