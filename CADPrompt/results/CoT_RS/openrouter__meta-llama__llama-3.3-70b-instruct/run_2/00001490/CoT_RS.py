import cadquery as cq

cylinder = (cq.Workplane("XY")
             .circle(0.75)
             .extrude(0.48649)
             .faces("<Z")
             .circle(0.121621621621622)
             .cutThruAll())

cylinder.val().exportStl("CoT_RS.stl")