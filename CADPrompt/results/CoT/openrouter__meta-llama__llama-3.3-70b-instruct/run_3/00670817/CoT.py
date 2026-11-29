from cadquery import cq

cq = cq
# Create a sketch of a circle with a diameter of 1.5 units
result = (cq.Workplane("XY")
           .circle(0.75).extrude(0.113636)
           .faces(">Z")
           .workplane()
           .circle(0.369318).cutThruAll())

result.val().exportStl("CoT.stl")