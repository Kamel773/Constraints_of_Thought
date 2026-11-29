from cadquery import cq

# Sketch the isosceles triangle
triangle = (cq.Sketch()
              .segment((0, 0), (0.595715, 0))
              .segment((0.595715, 0), (1.19143, 0))
              .segment((1.19143, 0), (0.595715, 0.85714))
              .segment((0.595715, 0.85714), (0, 0), 'arc')
              )

# Round the edges of the two bottom corners of the triangle
rounded_triangle = (triangle
                    .fillet(0.094286)
                    .fillet(0.094286)
                    )

# Cut off the top corner of the triangle with a straight line
cut_triangle = (rounded_triangle
                 .segment((0.297857, 0.428571), (0.893572, 0.428571))
                 )

# Sketch small circular holes near each corner of the triangle
holes = (cq.Sketch()
         .circle(0.047143, (0.119143, 0.047143))
         .circle(0.047143, (1.07229, 0.047143))
         )

# Combine the triangle and holes sketches
sketch = (cut_triangle
           .combine(holes)
           )

# Extrude the sketch to a height of 0.085714 units
extruded_sketch = (sketch
                   .extrude(0.085714)
                   )

# Cut a rectangular section from the top flat edge
rectangular_cut = (extruded_sketch
                   .faces('>Z').workplane(-0.042857)
                   .rect(0.159, 0.042857, centered=True)
                   .cutThruAll()
                   )

# Cut a cylindrical hole near the base center
if hasattr(rectangular_cut, 'val'):
    cylindrical_hole = (rectangular_cut.val()
                     .faces('<Z').workplane(0.042857)
                     .circle(0.047143)
                     .cutThruAll()
                     )
else:
    cylindrical_hole = (rectangular_cut
                     .faces('<Z').workplane(0.042857)
                     .circle(0.047143)
                     .cutThruAll()
                     )

# Rotate and translate the final object
final_object = (cylindrical_hole
                 .rotate((0, 0, 0), (0, 0, 1), 45)
                 .translate((0, 0, 1))
                 )

# Save the final object as an STL file
if hasattr(final_object, 'val'):
    final_object.val().exportStl('CoT_RS.stl')
else:
    final_object.exportStl('CoT_RS.stl')