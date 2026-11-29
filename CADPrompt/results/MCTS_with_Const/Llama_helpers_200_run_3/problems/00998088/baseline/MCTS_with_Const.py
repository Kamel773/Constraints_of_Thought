import cadquery as cq
from cadquery import selectors
result = (
    cq.Workplane("XY")
   .rect(1.5, 0.413793)
   .extrude(0.031034)
   .faces("<Z")
   .fillet(0.005)
   .faces(">Z")
   .fillet(0.005)
    - (
        cq.Workplane("XY")
       .rect((1.5 - 1.28276)/2, 0.413793 - 0.31034)
       .extrude(-0.031034)
       .translate((1.5/2 - (1.5 - 1.28276)/4, 0))
        - (
            cq.Workplane("XY")
           .rect((1.5 - 1.28276)/2, 0.413793 - 0.31034)
           .extrude(-0.031034)
           .translate((-1.5/2 + (1.5 - 1.28276)/4, 0))
        )
    )
).val()
result.exportStl("MCTS_with_Const.stl")