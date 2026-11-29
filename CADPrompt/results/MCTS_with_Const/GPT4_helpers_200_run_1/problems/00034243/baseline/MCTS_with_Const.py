import cadquery as cq
import math
main_diameter = 1.5
main_radius = main_diameter / 2.0
main_height = 0.1
hole_diameter = 0.1124
hole_radius = hole_diameter / 2.0
padding = 0.041187
offset = main_radius - hole_radius - padding
positions = [
    ( offset,  offset),
    ( offset, -offset),
    (-offset, -offset),
    (-offset,  offset)
]
wp = cq.Workplane('XY').circle(main_radius).extrude(main_height)
wp = wp.faces('>Z').workplane(centerOption='CenterOfMass')
for x, y in positions:
    wp = wp.pushPoints([(x, y)])
wp = wp.hole(hole_diameter, main_height)
wp = wp.rotate((0, 0, 0), (0, 0, 1), 45)
wp = wp.rotate((0, 0, 0), (0, 1, 0), 90)
wp = wp.translate((0, 0, -main_height / 2.0))
result = wp
result.val().exportStl("MCTS_with_Const.stl")