from cadquery import cq

# Create a sketch of a rectangle
result = (cq.Workplane("XY")
           .rect(1.125, 1.5)
           .extrude(0.039474)
           # Add two small holes on the left side of the rectangle
           .faces("+Z")
           .fillet(0.01)
           .faces("-X")
           .workplane()
           .moveTo(0.108553, 0.098684)
           .circle(0.059211/2)
           .cutThruAll()
           .workplane()
           .moveTo(0.108553, 1.5 - 0.098684)
           .circle(0.059211/2)
           .cutThruAll())

# Save the output with .val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")