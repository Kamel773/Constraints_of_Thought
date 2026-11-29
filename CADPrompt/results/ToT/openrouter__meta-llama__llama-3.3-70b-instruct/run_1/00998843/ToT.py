from cadquery import cq

tiered_object = (cq.Workplane("XY")
                 .rect(0.5, 0.75)
                 .extrude(0.15)
                 .workplane(offset=0.15)
                 .rect(0.5, 0.35)
                 .extrude(0.15)
                 .workplane(offset=-0.15)
                 .hole(0.1, 0.3)
                 .val()
                 .exportStl("ToT.stl"))