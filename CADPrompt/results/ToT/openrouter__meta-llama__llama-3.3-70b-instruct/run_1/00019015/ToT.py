from cadquery import cq

cq = cq
# Create a cylinder
result = (cq.Workplane("XY")
          .circle(1.31858 / 2).extrude(0.468766))
# Create a rectangular prism
rectangular_prism = (cq.Workplane("XY")
                      .rect(1.5, 0.1875).extrude(0.075))
# Position the rectangular prism on top of the cylinder
combined = result.union(rectangular_prism.translate((0, 0, 0.468766)))
# Export the result as an STL file
combined.val().exportStl("ToT.stl")