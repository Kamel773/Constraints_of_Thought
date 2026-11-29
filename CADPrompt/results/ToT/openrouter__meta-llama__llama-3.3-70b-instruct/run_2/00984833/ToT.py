from cadquery import cq

tiered_rectangular_object = (cq.Workplane("XY")
                             .rect(0.475652, 0.049547)
                             .extrude(0.317101)
                             .faces(">Z")
                             .workplane(centerOption="CenterOfMass")
                             .rect(0.475652, 0.198188)
                             .extrude(0.317101)
                            )

tiered_rectangular_object.val().exportStl("ToT.stl")