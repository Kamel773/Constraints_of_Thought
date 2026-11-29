from cadquery import cq

# Create the first trapezoidal prism
result = (cq.Workplane("XY")
          .rect(1.11043, 1.0011)
          .extrude(-0.625913)
          .faces(">Z")
          .rect(0.55953, 1.0011)
          .extrude(0.625913)
          .union(cq.Workplane("XY")
                 .rect(1.11043, 1.0011)
                 .extrude(-0.625913))
           )

# Create the second trapezoidal prism
trapezoid2 = (cq.Workplane("XY")
             .rect(1.27908, 0.201835)
             .extrude(-0.75)
             .faces(">Z")
             .rect(0.619642, 0.201835)
             .extrude(0.75)
             .union(cq.Workplane("XY")
                    .rect(1.27908, 0.201835)
                    .extrude(-0.75))
              )

# Attach the second trapezoid to the first trapezoid
result = result.union(trapezoid2.translate((0.5*(1.11043-1.27908), 0, 0)).rotate((0,0,0), (0,1,0), 0))

# Export the result to an STL file
result.val().exportStl("ToT.stl")