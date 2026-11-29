from cadquery import cq

# Create a new CADQuery assembly
assembly = cq

# Sketch the isosceles triangle
triangle = (cq.Sketch()
           .segment((0, 0), (0.595715, 0))
           .segment((0.595715, 0), (1.19143, 0))
           .segment((1.19143, 0), (0.595715, 0.85714))
           .segment((0.595715, 0.85714), (0, 0), 'arc')
             )

# Round the edges of the two bottom corners of the triangle
rounded_triangle = (triangle
                 .fillet(0.094286, [(0, 0), (0.595715, 0)], 'arc')
                 .fillet(0.094286, [(1.19143, 0), (0.595715, 0)], 'arc')
                   )

# Cut off the top corner of the triangle with a straight line
flat_triangle = (rounded_triangle
               .vertex((0.595715, 0.85714))
               .lineTo((0.5, 0.8))
               .lineTo((0.7, 0.8))
               .close()
                 )

# Sketch small circular holes near each corner of the triangle
holes = (cq.Sketch()
       .circle(0.047143, (0.1, 0.1))
       .circle(0.047143, (1.09143, 0.1))
         )

# Extrude the sketch to a height of 0.085714 units
extruded_shape = (flat_triangle
               .extrude(0.085714)
                 )

# Cut a rectangular section from the top flat edge
rectangular_cut = (extruded_shape
                .faces('>Z')
                .rect(0.2, 0.1, (0.5, 0.8))
                .cutThruAll()
                  )

# Cut a cylindrical hole near the base center
cylindrical_hole = (rectangular_cut
                 .faces('<Z')
                 .circle(0.047143, (0.595715, 0.042857))
                 .cutThruAll()
                   )

# Rotate and translate the final object to align and position it as required
final_object = (cylindrical_hole
             .rotate((0, 0, 0), (0, 0, 1), 45)
             .translate((0, 0, 1))
               )

# Save the output as an STL file
final_object.val().exportStl("ToT.stl")