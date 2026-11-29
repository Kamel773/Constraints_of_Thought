from cadquery import cq

cyl = (cq.Workplane("XY")
       .circle(0.01131).extrude(0.75)
       )

hole1 = (cq.Workplane("XY")
         .circle(0.007738).extrude(0.1)
         .translate((0, 0, 0.7))
         .translate((0.004167, 0, 0))
         )

hole2 = (cq.Workplane("XY")
         .circle(0.007738).extrude(0.1)
         .translate((0, 0, 0.05))
         .translate((0.123228, 0, 0))
         )

hole3 = (cq.Workplane("XY")
         .circle(0.007738).extrude(0.1)
         .translate((0, 0, 0.05))
         .translate((0.06399, 0, 0))
         )

result = cyl.cut(hole1).cut(hole2).cut(hole3)
result = result.rotate((0, 0, 0), (0, 1, 0), 90).translate((0, 0, 0.375))
result.val().exportStl("ToT.stl")