import cadquery as cq
import math
main_diam = 1.5
main_radius = main_diam / 2.0
main_height = 0.1
hole_diam = 0.1124
hole_radius = hole_diam / 2.0
padding = 0.041187
hole_offset = (main_radius - hole_radius - padding)
hole_positions = [
    ( hole_offset,  hole_offset),
    (-hole_offset,  hole_offset),
    (-hole_offset, -hole_offset),
    ( hole_offset, -hole_offset)
]
result = cq.Workplane("XY").circle(main_radius).extrude(main_height)
for x, y in hole_positions:
    result = result.faces("<Z").workplane().pushPoints([(x, y)]).hole(hole_diam, main_height)
result = result.rotate((0, 0, 0), (0, 0, 1), 45)
result = result.rotate((0, 0, 0), (0, 1, 0), 90)
result = result.translate((-main_height/2, 0, 0))
result.val().exportStl("MCTS_with_Const.stl")