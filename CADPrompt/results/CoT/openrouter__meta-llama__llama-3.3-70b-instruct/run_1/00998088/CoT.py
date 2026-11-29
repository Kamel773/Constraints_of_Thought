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
              .fillet(0.025)
              )

# Extrude the small rectangle
small_rect = small_rect.extrude(0.031034)

# Negatively extrude small rectangle sketches to create cutouts
result = (result
           .faces("<Z")
           .workplane(-0.031034)
           .placeAndCut(small_rect, (-0.5 * (1.5 - small_rect_length * 2)), 0)
           .placeAndCut(small_rect, (0.5 * (1.5 - small_rect_length * 2)), 0)
           )

# Save the output as an STL file
result.val().exportStl("CoT.stl")