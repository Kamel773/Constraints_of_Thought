import cadquery as cq
side = 0.86802
semi_dia = 0.86802
semi_rad = semi_dia / 2
height = 0.152284
sketch = (
    cq.Workplane("XY")
    .rect(side, side)
)
sketch = (
    sketch
    .moveTo(0, side / 2)
    .threePointArc((semi_rad, side / 2 + semi_rad), (0, side / 2 + semi_rad))
    .threePointArc((-semi_rad, side / 2 + semi_rad), (0, side / 2))
    .close()
)
result = sketch.extrude(height)
result.val().exportStl("MCTS_with_Const.stl")