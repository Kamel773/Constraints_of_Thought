from cadquery import cq

# Create a new CadQuery assembly
ring = (cq.Workplane("XY")
         .circle(0.75)
         .extrude(0.01463)
      )

# Create a hole in the ring
hole = (cq.Workplane("XY")
         .circle(0.72616)
         .extrude(0.01463)
      )

# Subtract the hole from the ring to create the desired shape
result = ring - hole

# Save the result as an STL file
result.val().exportStl("CoT.stl")