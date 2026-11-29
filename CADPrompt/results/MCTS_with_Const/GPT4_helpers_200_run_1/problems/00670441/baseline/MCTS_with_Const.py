import cadquery as cq
import math
side = 1.00328
n = 8
circumradius = side / (2 * math.sin(math.pi / n))
height = 0.271665
result = (
    cq.Workplane('XY')
    .polygon(nSides=8, diameter=2*circumradius)
    .extrude(height)
)
result = result.rotate((0,0,0), (0,0,1), 22.4)
result = result.rotate((0,0,0), (1,0,0), -90)
result = result.translate((-0.176576, 0, 0.286546))
result.val().exportStl("MCTS_with_Const.stl")