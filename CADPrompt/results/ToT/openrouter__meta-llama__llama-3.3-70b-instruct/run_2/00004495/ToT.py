from cadquery import cq

cq = cq
# Create a new CADQuery assembly
result = (cq.Workplane("XY")
           .circle(0.428571 / 2).extrude(0.75)
           .faces("<Z")
           .hole(0.267857 / 2)
           )

result.val().exportStl("ToT.stl")