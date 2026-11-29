from cadquery import cq

dimensions = (0.61135, 0.36026, 0.33843)
rectangular_prism = (cq.Workplane("XY")
                     .rect(dimensions[0], dimensions[1])
                     .extrude(dimensions[2]))

# Save the result as an STL file
rectangular_prism.val().exportStl("CoT.stl")