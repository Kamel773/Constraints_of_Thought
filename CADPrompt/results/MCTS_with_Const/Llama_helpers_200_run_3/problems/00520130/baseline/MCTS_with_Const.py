import cadquery as cq
result = (
    cq.Workplane("XY")
   .rect(1.05, 0.375)
   .extrude(0.9)
    - 
    cq.Workplane("XY")
   .rect(0.6, 0.15)
   .center(0.225, 0)
   .extrude(-0.9)
    - 
    cq.Workplane("XY")
   .rect(0.6, 0.15)
   .center(0.225, 0)
   .mirror("Y")
   .extrude(-0.9)
).val()
result.exportStl("MCTS_with_Const.stl")