import cadquery as cq
star_points = [
    (0, 0.07722659),
    (0.01489577, 0.03904715),
    (0.07129721, 0.03904715),
    (0.01778815, 0.01070181),
    (0.05105054, -0.0378901),
    (0, -0.0083879),
    (-0.0539429, -0.03470857),
    (-0.02183747, 0.006074),
    (-0.07071871, 0.02429601),
    (-0.01865585, 0.036444),
    (0.0, 0.0772265)
]
scale_factor = 9.711714302145034
extrude_height = 0.0634998086654784
sketch = cq.Workplane("XY").polyline(star_points).close()
face = sketch.wire().toPending().faces().first()
solid = face.extrude(extrude_height)
result = solid.scale((scale_factor, scale_factor, scale_factor))
result.val().exportStl("MCTS_with_Const.stl")