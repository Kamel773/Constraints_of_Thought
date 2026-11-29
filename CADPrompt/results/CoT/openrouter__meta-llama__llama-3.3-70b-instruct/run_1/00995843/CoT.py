from cadquery import cq

tiered_cylinder = (cq.Workplane("XY")
                           .circle(0.283607)
                           .extrude(0.5625)
                           .faces(">Z")
                           .circle(0.133011)
                           .extrude(0.1875)
                           ).val().exportStl("CoT.stl")