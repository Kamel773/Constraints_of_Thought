from cadquery import cq

tot = (cq.Workplane("XY")
       .rect(1.125, 1.5)
       .extrude(0.06)
       .faces(">Z")
       .workplane()
       .rect(0.3825, 0.7575)
       .extrude(-0.03)
       )

tot.val().exportStl("ToT.stl")