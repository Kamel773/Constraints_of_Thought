from cadquery import cq

cylinder = (cq.Workplane("XY")
               .circle(0.75).extrude(0.1)
               .faces("<Z")
               .hole(0.0562)
               )

hole1 = (cq.Workplane("XY")
          .circle(0.0562).extrude(0.1)
          .translate((0.375 - 0.0281 - 0.041187, 0.375 - 0.0281 - 0.041187, 0))
          )

hole2 = (cq.Workplane("XY")
          .circle(0.0562).extrude(0.1)
          .translate((-(0.375 - 0.0281 - 0.041187), 0.375 - 0.0281 - 0.041187, 0))
          )

hole3 = (cq.Workplane("XY")
          .circle(0.0562).extrude(0.1)
          .translate((0.375 - 0.0281 - 0.041187, -(0.375 - 0.0281 - 0.041187), 0))
          )

hole4 = (cq.Workplane("XY")
          .circle(0.0562).extrude(0.1)
          .translate((-(0.375 - 0.0281 - 0.041187), -(0.375 - 0.0281 - 0.041187), 0))
          )

result = (cylinder
           .union(hole1)
           .union(hole2)
           .union(hole3)
           .union(hole4)
           .rotate((0,0,1),(0,0,0),45)
           .rotate((0,1,0),(0,0,0),90)
           .translate((0,0,-0.05))
           )

result.val().exportStl("CoT.stl")