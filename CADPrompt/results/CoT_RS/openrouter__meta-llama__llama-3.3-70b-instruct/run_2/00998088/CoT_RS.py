from cadquery import cq

# Create a sketch of a long rectangle
result = (cq.Workplane("XY")
          .rect(1.5, 0.413793)
          .extrude(0.031034)
           )

# Calculate dimensions for small rectangles
small_rect_length = (1.5 - 1.28276) / 2
small_rect_width = 0.413793 - 0.31034

# Draw sketches of two small rectangles with rounded edges
small_rect = (cq.Workplane("XY")
             .rect(small_rect_length, small_rect_width)
             .edges(">(X > 0) and (Y > 0)")
             .fillet(0.025)
             .edges(">(X > 0) and (Y < 0)")
             .fillet(0.025)
              )

# Negatively extrude these rectangle sketches to create cutouts
result = (result
          .faces(">Z")
          .workplane()
          .placeSketch(small_rect, (-0.5 * (1.5 - small_rect_length * 2), 0))
          .cutThruAll()
          .workplane()
          .placeSketch(small_rect, (0.5 * (1.5 - small_rect_length * 2), 0))
          .cutThruAll()
           )

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")