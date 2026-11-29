from cadquery import cq

tag = (cq.Workplane("XY")
       .rect(10, 1)
       .extrude(1)
       .faces("<Z")
       .fillet(0.1)
       .workplane(centerOption="CenterOfMass")
       .circle(0.5).cutThruAll()
       .translate((0.5 - 1 / 2, 0, 1 / 2 - 1))
       ).val().exportStl("CoT_RS.stl")