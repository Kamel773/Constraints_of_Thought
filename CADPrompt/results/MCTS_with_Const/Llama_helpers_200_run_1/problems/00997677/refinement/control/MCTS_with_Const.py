import cadquery as cq
result = (
    cq.Workplane("XY")
   .rect(1.5, 0.75)
   .extrude(0.034954)
   .union(
        cq.Workplane("XY")
       .rect(0.35911, 0.581568)
       .extrude(0.699153)
       .translate((0.055864 + 0.35911 / 2, 0.055864 + 0.581568 / 2, 0.034954))
    )
   .union(
        cq.Workplane("XY")
       .rect(0.35911, 0.581568)
       .extrude(0.699153)
       .translate((0.055864 + 0.35911 / 2, -0.055864 - 0.581568 / 2, 0.034954))
    )
).val().exportStl("MCTS_with_Const.stl")