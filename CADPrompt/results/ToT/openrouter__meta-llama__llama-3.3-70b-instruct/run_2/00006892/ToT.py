from cadquery import cq

def create_prism():
    # Create a rectangular prism
    prism = (cq.Workplane("XY")
               .rect(1.5, 0.52105)
               .extrude(0.15789)
              )

    # Calculate the diameter of the semi-circle
    diameter = 0.5 * 1.5 + 2 * 0.067116
    radius = diameter / 2

    # Cut out a semi-circle shape from the length of the rectangular prism
    prism = (prism
             .faces(">Z")
             .workplane(centerOption="CenterOfMass")
             .moveTo(-0.75, 0)
             .circle(radius)
             .extrude(-0.15789, combine=True)
             .cut(prism)
            )

    return prism

# Save the output as an STL file
result = create_prism().val().exportStl("ToT.stl")