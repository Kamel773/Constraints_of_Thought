from cadquery import cq

# Create a sketch of a long rectangle
rect = cq.Workplane("XY").rect(1.5, 0.413793).extrude(0.031034)

# Calculate dimensions for small rectangles
small_rect_length = (1.5 - 1.28276) / 2
small_rect_width = 0.413793 - 0.31034

# Create sketches of small rectangles with rounded edges
small_rect = (cq.Workplane("XY")
             .rect(small_rect_length, small_rect_width)
             .fillet(0.025)
             .extrude(0.031034))

# Negatively extrude small rectangle sketches to create cutouts
cutout = small_rect

# Create two symmetric cutouts
cutouts = (cq.Workplane("XY")
          .union(cutout.translate((small_rect_length/2 + 1.28276/2 + small_rect_length/2), 0, 0))
          .union(cutout.translate((-small_rect_length/2 - 1.28276/2 - small_rect_length/2), 0, 0)))

# Subtract cutouts from main rectangle
result = rect.cut(cutouts)

# Save the result as an STL file
result.val().exportStl("CoT.stl")