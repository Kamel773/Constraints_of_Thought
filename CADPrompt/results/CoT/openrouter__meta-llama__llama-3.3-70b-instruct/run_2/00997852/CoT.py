from cadquery import cq

tiered_rect = (cq.Workplane("XY")
               .rect(1.5, 0.153061)
               .extrude(0.918367)
               .faces("+Z")
               .workplane(centerOption="CenterOfMass")
               .rect(1.43878/2, 0.841837/2)
               .extrude(0.229592)
               )

tiered_rect.val().exportStl("CoT.stl")