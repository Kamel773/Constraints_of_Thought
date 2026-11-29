import cadquery as cq
base = 0.20312
height = 0.20312
extrude_height = 0.75
# Define triangle vertices explicitly to ensure right triangle with given base and height
pts = [(0, 0), (base, 0), (0, height)]
triangle = cq.Workplane('XY').polyline(pts).close()
solid = triangle.extrude(extrude_height)
# Rotate -90 degrees around Y axis, origin (0,0,0) and axis (0,1,0)
result = solid.rotate((0, 0, 0), (0, 1, 0), -90)
result.val().exportStl("MCTS_with_Const.stl")
