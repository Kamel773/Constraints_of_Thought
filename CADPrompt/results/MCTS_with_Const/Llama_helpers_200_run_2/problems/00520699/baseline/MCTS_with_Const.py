import cadquery as cq
from cadquery import selectors
result = (cq.Workplane("XY")
    .circle(0.075).extrude(0.0375)
    .faces(">Z").workplane()
    .rect(0.691425, 0.093715).extrude(0.02625)
    .rotate((0, 0, 0), (0, 0, 1), 90)
).val()
result.exportStl("MCTS_with_Const.stl")