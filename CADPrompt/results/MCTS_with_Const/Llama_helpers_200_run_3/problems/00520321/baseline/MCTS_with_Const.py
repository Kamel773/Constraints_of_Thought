import cadquery as cq
result = (
    cq.Workplane("XY")
   .box(1.23418, 0.617188, 0.75)
   .faces(">Z")
   .fillet(0.01)
   .union(
        cq.Workplane("XY")
       .moveTo((1.23418 / 2) - (0.380469 / 2) - 0.118359, 0)
       .circle(0.380469 / 2)
       .extrude(-0.140625)
    )
   .union(
        cq.Workplane("XY")
       .moveTo((1.23418 / 2) + (0.380469 / 2) + 0.118359, 0)
       .circle(0.380469 / 2)
       .extrude(-0.140625)
    )
).val()
result.exportStl("MCTS_with_Const.stl")