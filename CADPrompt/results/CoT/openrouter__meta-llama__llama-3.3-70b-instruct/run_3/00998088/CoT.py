# Import the necessary library
from cadquery import cq

# Create a sketch of a long rectangle
result = (cq.Workplane("XY")
          .rect(1.5, 0.413793)
          .extrude(0.031034)
           )

# Calculate dimensions for small rectangles
small_length = (1.5 - 1.28276) / 2
small_width = 0.413793 - 0.31034

# Draw sketches of small rectangles and round edges
small_rect = (cq.Workplane("XY")
             .rect(small_length, small_width)
             .extrude(0.031034)  # Extrude before fillet
             .faces("<Z")
             .fillet(0.025)
              )

# Negatively extrude small rectangle sketches to create cutouts
result = (result
        .faces("<Z")
        .fillet(0.025)
        .faces(">Z")
        .workplane(-0.031034)
        .moveTo(small_length/2 + 1.28276/2, small_width/2)
        .rect(small_length, small_width)
        .cutThruAll()
        .workplane(-0.031034)
        .moveTo(1.5 - small_length/2 - 1.28276/2, small_width/2)
        .rect(small_length, small_width)
        .cutThruAll()
         )

# Save the result as an STL file
result.val().exportStl("CoT.stl")