from cadquery import cq

# Create a new CadQuery assembly
result = (cq.Workplane("XY")
             .rect(0.337772, 0.75)
             .extrude(0.021792)
              # Subtract a smaller rectangle from the center of the base
             .faces("<Z").rect(0.337772/ 2 - 0.150508, 0.75 / 2 - 0.35664, centered=[True, True])
             .cutThruAll()
              # Extrude the U-shaped sketch by a small amount
             .faces("<Z").fillet(0.001))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")