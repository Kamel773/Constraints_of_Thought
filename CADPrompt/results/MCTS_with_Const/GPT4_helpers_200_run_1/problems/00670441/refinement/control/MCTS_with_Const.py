import cadquery as cq
import math
side = 1.00328
n = 8
circumradius = side / (2 * math.sin(math.pi / n))
height = 0.271665
# Create regular octagon in XY, circumscribed about given circumradius
oct = (
    cq.Workplane('XY')
    .polygon(nSides=8, diameter=2*circumradius)
    .extrude(height)
)
# Apply rotations: Z 22.4 deg, then X -90 deg
oct = oct.rotate((0,0,0), (0,0,1), 22.4)
oct = oct.rotate((0,0,0), (1,0,0), -90)
# Translate to specified position
oct = oct.translate((-0.176576, 0, 0.286546))
result = oct
result.val().exportStl("MCTS_with_Const.stl")