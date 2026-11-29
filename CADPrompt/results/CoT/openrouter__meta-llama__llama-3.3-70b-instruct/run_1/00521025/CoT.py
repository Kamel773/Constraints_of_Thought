from cadquery import cq

# Create a rectangular prism
result = (cq.Workplane("XY")
           .rect(1, 0.1)
           .extrude(1.25)
           # Extrude the rectangle slightly
           .faces("<Z")
           .fillet(0.01)
           # Create a rectangular hole
           .workplane(offset=0.25)
           .rect(0.5, 0.1)
           .cutBlind(-0.075)
           # Translate the structure for better positioning and visualization
           .translate((0.5, 0, 0.5)))

# Save the result as an STL file
result.val().exportStl("CoT.stl")