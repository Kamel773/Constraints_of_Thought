import cadquery as cq
result = (
  cq.Workplane("XY")
 .circle(0.358436 / 2)
 .extrude(0.02193)
 .faces("<Z")
 .rect(0.192347, 0.592709, forConstruction=True)
 .workplane(offset=0.02193)
 .rect(0.192347, 0.592709)
 .extrude(7 * 0.592709 - 0.02193)
 .faces(">Z")
 .hole(0.052367 / 2, 0.048552)
 .cut(
        cq.Workplane("XY")
     .circle(0.358436 / 2)
     .extrude(0.029536)
    )
).val().exportStl("MCTS_with_Const.stl")