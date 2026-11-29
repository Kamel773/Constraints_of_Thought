from cadquery import cq

cq = cq
# Create a sketch of a rectangle
result = (cq.Workplane("XY")
           .rect(1.125, 1.5)
           .extrude(0.039474)
           # Add two small holes on the left side of the rectangle
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .hole(0.059211 / 2, 0.108553 + 0.059211 / 2)
           .workplane(offset=1.5 - 2 * 0.098684)
           .hole(0.059211 / 2, 0.108553 + 0.059211 / 2)
           )
# Save the output as an STL file
result.val().exportStl("ToT.stl")