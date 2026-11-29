import cadquery as cq
length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = height - 0.1875
wp = cq.Workplane('XY')
pts = [
    (0, 0),
    (length, 0),
    (length, width),
    (0, width),
    (0, 0)
]
wire = wp.polyline(pts).close()
# Select vertices using a string selector matching the two bottom vertices
wire = wire.vertices('((X == 0 and Y == 0) or (X == {0} and Y == 0))'.format(length)).fillet(fillet_radius)
solid = wire.extrude(height)
result = solid
result.val().exportStl("MCTS_with_Const.stl")