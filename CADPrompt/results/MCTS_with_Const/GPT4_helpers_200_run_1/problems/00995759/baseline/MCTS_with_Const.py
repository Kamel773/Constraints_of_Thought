import cadquery as cq
length = 0.75
width = 0.5
height = 0.375
semi_dia = 0.5357
semi_rad = semi_dia / 2
rect_sketch = cq.Workplane("XY").rect(length, width)
solid = rect_sketch.extrude(height)
side_face = solid.faces("<Y")
semi_circle = (
    side_face.workplane(centerOption="CenterOfMass")
    .moveTo(0, 0)
    .radiusArc((semi_rad, 0), semi_rad)
    .threePointArc((0, semi_rad), (-semi_rad, 0))
    .close()
)
result = semi_circle.cutBlind(-height)
result.val().exportStl("MCTS_with_Const.stl")