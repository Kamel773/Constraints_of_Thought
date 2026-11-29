import cadquery as cq; import numpy as np
result = (
    cq.Workplane("XY")
   .rect(1.11043/2, 1.0011)
   .extrude(0.625913)
   .faces("<Z").edges("<X").fillet(0.27545)
   .faces(">Z").edges("<X").fillet(0.11959)
   .union(
        cq.Workplane("XY")
       .rect(1.27908/2, 0.201835)
       .extrude(0.75)
       .faces("<Z").edges("<X").fillet(0.32979)
       .faces(">Z").edges("<X").fillet(0.13981)
       .translate((1.11043/2 - 1.27908/2, 0, 0))
       .rotate((0,0,0), (0,0,1), 0)
    )
)
result.val().exportStl("MCTS_with_Const.stl")