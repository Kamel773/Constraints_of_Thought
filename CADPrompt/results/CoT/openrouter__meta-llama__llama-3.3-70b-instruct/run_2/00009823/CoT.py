from cadquery import cq

# Create a 3D hexagonal prism
hex_prism = (cq.Workplane("XY")
               .polygon(6, 1.5)  # 6 sides, each side having a length of 1.5 units
               .extrude(0.016238)  # extrusion height of 0.016238 units
              )

# Save the output as an STL file
hex_prism.val().exportStl("CoT.stl")