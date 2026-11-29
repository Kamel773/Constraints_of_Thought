from cadquery import cq

cylinder = (cq.Workplane("XY")
               .circle(0.01131).extrude(0.75)
               )

hole1 = (cq.Workplane("XY")
           .circle(0.007738).extrude(0.1)
           .translate((0, 0, 0.7)))

hole2 = (cq.Workplane("XY")
           .circle(0.007738).extrude(0.1)
           .translate((0.004167, 0, 0.05)))

hole3 = (cq.Workplane("XY")
           .circle(0.007738).extrude(0.1)
           .translate((0.123228, 0, 0.05)))

assembly = (cylinder
             .cut(hole1)
             .cut(hole2)
             .cut(hole3)
             .rotate((0, 0, 0), (1, 0, 0), 90)
             .translate((0, 0, -0.375)))

result = assembly.val().exportStl("ToT.stl")