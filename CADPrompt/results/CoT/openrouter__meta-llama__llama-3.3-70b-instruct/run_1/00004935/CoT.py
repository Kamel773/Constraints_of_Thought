from cadquery import cq

cq = cq
# Create a larger base cylinder
base_cylinder = (cq.Workplane("XY")
                   .circle(0.75)
                   .extrude(0.114796)
                    )
# Create a smaller top cylinder
smaller_cylinder = (cq.Workplane("XY")
                    .circle(0.589285)
                    .extrude(0.306123)
                     )
# Combine the two cylinders by placing the smaller one on top of the larger one
result = base_cylinder.union(smaller_cylinder.translate((0, 0, 0.114796)))
# Save the result as an STL file
result.val().exportStl("CoT.stl")