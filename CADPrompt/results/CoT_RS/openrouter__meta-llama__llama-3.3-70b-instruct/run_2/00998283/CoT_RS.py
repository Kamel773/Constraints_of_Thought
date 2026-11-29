from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY")

# Create a sketch of an isosceles trapezium
trapezium = (cq.Sketch()
                 .rect(0.3, 0.1875)
                 .vertices()
                 .fillet(0.0375)
                 .wires()
                 .add(cq.Sketch().rect(0.225, 0.1875).wires())
                 .consolidate()
                 )

# Extrude the trapezium to form the prism
prism = (cq.Workplane("XY")
          .placeSketch(trapezium)
          .extrude(0.75)
          )

# Add the prism to the assembly and save as STL file
result = prism.val().exportStl("CoT_RS.stl")