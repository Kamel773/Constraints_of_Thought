from cadquery import cq

def create_prism():
    # Create a rectangular prism
    prism = (cq.Workplane("XY")
              .rect(1, 0.1)
              .extrude(1.25)
               # Extrude the rectangle slightly
              .faces("<Z").fillet(0.01)
               # Create a rectangular hole
              .faces(">Z").workplane(-1.25 + 0.075 + 0.25)
              .rect(0.5, 0.1).cutThruAll()
               # Translate the structure for better positioning and visualization
              .translate((0.5, -0.05, 0))
              )
    return prism

# Save the output as an STL file
result = create_prism().val().exportStl("ToT.stl")