import cadquery as cq
length = 0.75
width = 0.5
height = 0.375
semi_diam = 0.5357
semi_rad = semi_diam / 2
result = cq.Workplane('XY').rect(length, width).extrude(height)
front_face = result.faces('>Y')
center_y = width / 2
center_z = height / 2
semi_circle_sketch = (
    front_face.workplane(centerOption='CenterOfMass').center(0, center_z - height/2)
    .moveTo(-semi_rad, 0)
    .threePointArc((0, semi_rad), (semi_rad, 0))
    .lineTo(-semi_rad, 0)
    .close()
)
result = semi_circle_sketch.cutBlind(-0.06)
result.val().exportStl("MCTS_with_Const.stl")
