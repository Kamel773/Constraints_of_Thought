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
               .extrude(0.031034)  # Extrude before using as a cutout
               )

# Negatively extrude small rectangle sketches to create cutouts
cutout = small_rect

# Create two cutouts symmetrically placed and aligned with edges of main rectangle
result = (result
           .faces(">Z")
           .fillet(0.025)
           .faces("<Z")
           .cut(cq.Workplane("XY").rect(small_rect_length, small_rect_width).fillet(0.025).extrude(-0.031034).translate((-(1.5 - small_rect_length)/2, 0, 0)))
           .cut(cq.Workplane("XY").rect(small_rect_length, small_rect_width).fillet(0.025).extrude(-0.031034).translate(((1.5 - small_rect_length)/2, 0, 0)))
           )

# Save the result as STL file
result.val().exportStl("CoT_RS.stl")