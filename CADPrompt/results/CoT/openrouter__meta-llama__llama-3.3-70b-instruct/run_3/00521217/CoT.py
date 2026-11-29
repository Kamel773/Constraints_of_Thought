from cadquery import cq

cylinder = (cq.Workplane("XY")
               .circle(0.059646 / 2)
               .extrude(0.750036)
               )

cylinder2 = (cq.Workplane("XY")
                .circle(0.059646 / 4)
                .extrude(3.75018)
                .translate((0, 0, -3.75018))
               )

result = cylinder.union(cylinder2)
result.val().exportStl("CoT.stl")