import cadquery as cq
length = 0.75
width = 0.5
height = 0.375
semi_dia = 0.5357
semi_rad = semi_dia / 2
# Create base rectangle and extrude
solid = cq.Workplane("XY").rect(length, width).extrude(height)
# Select the positive Y face (one of the longer sides)
side_face = solid.faces("+Y")
# Create semi-circle sketch on that face, aligned so flat edge is flush with rectangle's side
semi_circle_sketch = (
    side_face.workplane(origin=(0, width/2, 0))
    .moveTo(0, semi_rad)
    .radiusArc((semi_rad, 0), semi_rad)
    .radiusArc((0, -semi_rad), semi_rad)
    .radiusArc((-semi_rad, 0), semi_rad)
    .close()
)
# Cut the semi-circle through the solid
result = semi_circle_sketch.cutBlind(-height)
result.val().exportStl("MCTS_with_Const.stl")
