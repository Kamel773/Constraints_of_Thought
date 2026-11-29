from cadquery import cq

table = (cq.Workplane("XY")
           .rect(1.5, 0.75)
           .extrude(0.034954)
           .faces("<Z")
           .workplane(centerOption="CenterOfMass")
           .rect(0.35911, 0.581568).extrude(0.699153)
           .translate((0.5 - 0.055864 - 0.35911/2, 0, 0))
           .union(
               cq.Workplane("XY")
               .rect(0.35911, 0.581568)
               .extrude(0.699153)
               .translate((-0.5 + 0.055864 + 0.35911/2, 0, 0))
           )
           .translate((0, 0, -0.699153))
       )
table.val().exportStl("ToT.stl")