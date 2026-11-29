from cadquery import cq
# Create the table surface
result = (cq.Workplane("XY").rect(1.5, 0.32143).extrude(0.064286))
# Create the first leg
leg1 = (cq.Workplane("XY").rect(0.064286, 0.32143).extrude(0.47129))
# Create the second leg
leg2 = (cq.Workplane("XY")).rect(0.064286, 0.32143).extrude(0.47129)
# Position the legs on the table
result = result.union(leg1.translate((0.5 - 1.5/3, -0.32143/2, 0.064286)))
result = result.union(leg2.translate((1.5 - 0.5 + 1.5/3, -0.32143/2, 0.064286)))
# Save the result to an STL file
result.val().exportStl("ToT.stl")