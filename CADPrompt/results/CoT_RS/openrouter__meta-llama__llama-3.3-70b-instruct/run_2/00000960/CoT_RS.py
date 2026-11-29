from cadquery import cq

# Create the first rectangle
result = (cq.Workplane("XY")
           .rect(0.75, 0.75)
           .extrude(0.00195))

# Create the second rectangle
result = (result.union(cq.Workplane("XY")
                          .transformed(offset=(0.75, 0, 0.00195/2))
                          .rect(0.281257, 0.0625)
                          .extrude(0.00195)))

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")