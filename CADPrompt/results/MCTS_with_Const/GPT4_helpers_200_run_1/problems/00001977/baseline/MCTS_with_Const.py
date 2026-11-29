import cadquery as cq
base = 0.20312
height = 0.20312
extrude_height = 0.75
triangle = (
    cq.Workplane('XY')
    .polyline([(0, 0), (base, 0), (0, height), (0, 0)])
    .close()
)
solid = triangle.extrude(extrude_height)
result = solid.rotate((0, 0, 0), (0, 1, 0), -90)
result.val().exportStl("MCTS_with_Const.stl")