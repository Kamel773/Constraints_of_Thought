from cadquery import cq

cq = cq
# Sketch the cross-section for the first half of the pipe with the smaller hole diameter
result = (cq.Workplane("XY")
           .circle(0.166071, forConstruction=True)
           .circle(0.332143 / 2)
           .extrude(0.242143)
           # Sketch the cross-section for the second half of the pipe with the larger hole diameter
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .circle(0.364286, forConstruction=True)
           .circle(0.728571 / 2)
           .extrude(0.321568)
           )

result.val().exportStl("ToT.stl")