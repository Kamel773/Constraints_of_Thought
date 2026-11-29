from cadquery import cq

# Create a new CADQuery assembly
assy = cq

# Sketch an isosceles triangle
triangle = (cq.Sketch()
              .segment((0, 0), (0.595715, 0))
              .segment((0.595715, 0), (1.19143, 0))
              .segment((1.19143, 0), (0.595715, 0.85714))
              .segment((0.595715, 0.85714), (0, 0))
              .fillet(0.094286)
               )

# Cut off the top corner of the triangle
triangle = (triangle
            .segment((0.595715, 0.85714), (0.5, 0.85714))
            .segment((0.5, 0.85714), (1.09143, 0.85714))
             )

# Sketch small circular holes near each corner
holes = (cq.Sketch()
         .circle(0.047143, (0.1, 0.1))
         .circle(0.047143, (1.09143, 0.1))
          )

# Extrude the sketch to form the 3D object
result = (cq.Workplane('XY').placeSketch(triangle)
          .extrude(0.085714)
           )

# Cut a rectangular section from the top flat edge
result = (result
         .faces('>Z').workplane(-0.042857)
         .rect(0.2, 0.1, centered=True)
         .cutThruAll()
          )

# Cut a cylindrical hole near the base center
result = (result
         .faces('<Z').workplane(0.042857)
         .circle(0.047143).cutThruAll()
          )

# Rotate and translate the final object
result = (result
         .rotate((0, 0, 0), (0, 0, 1), 45)
         .translate((0, 0, 1))
          )

# Save the result as an STL file
result.val().exportStl("ToT.stl")