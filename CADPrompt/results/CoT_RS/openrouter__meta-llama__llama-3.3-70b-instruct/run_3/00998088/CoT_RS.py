from cadquery import cq

# Create a sketch of a long rectangle
result = (cq.Workplane("XY")
           .rect(1.5, 0.413793)
           .extrude(0.031034)
           )

# Calculate dimensions for small rectangles
small_rect_length = (1.5 - 1.28276) / 2
small_rect_width = 0.413793 - 0.31034

# Draw sketches of small rectangles and round edges
small_rect = (cq.Workplane("XY")
               .rect(small_rect_length, small_rect_width)
               .extrude(0.031034)  # Extrude the small rectangle before fillet
               .fillet(0.025)
               )

# Negatively extrude small rectangle sketches to create cutouts
result = (result
           .faces(">Z")
           .fillet(0.01)
           .faces("<X and >Y")
           .workplane(centerOption="CenterOfMass")
           .placeSketch(small_rect, (-0.5 + small_rect_length/2, 0))
           .cutThruAll()
           .faces("<X and <Y")
           .workplane(centerOption="CenterOfMass")
           .placeSketch(small_rect, (-0.5 + small_rect_length/2, -0.413793 + small_rect_width))
           .cutThruAll()
           )

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")