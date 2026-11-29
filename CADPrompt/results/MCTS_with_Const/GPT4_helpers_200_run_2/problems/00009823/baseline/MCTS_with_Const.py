import cadquery as cq
import math
num_sides = 6
side_length = 1.5
height = 0.016238
theta = math.pi / num_sides
radius = side_length / (2 * math.sin(math.pi / num_sides))
result = cq.Workplane('XY').polygon(num_sides, 2 * radius * math.sin(math.pi / num_sides)).extrude(height)
faces = result.faces('+Z')
top_face = faces.val()
edges = list(top_face.Edges())
pass
for e in edges:
    l = e.Length()
    pass
tess = result.val().tessellate(0.01)
pass
result.val().exportStl('MCTS_with_Const.stl')
