from cadquery import cq

cq = cq
# Create a sketch of the larger rectangle
result = (cq.Workplane("XY")
           .rect(1.125, 1.5)
           .extrude(0.06)
           # Sketch the smaller rectangle on the top face of the base object
           .faces(">Z")
           .workplane(centerOption="CenterOfMass")
           .rect(0.3825, 0.7575)
           # Negatively extrude the smaller rectangle to form the slot
           .cutThruAll()
           )
# Save the output as an STL file
result.val().exportStl("ToT.stl")