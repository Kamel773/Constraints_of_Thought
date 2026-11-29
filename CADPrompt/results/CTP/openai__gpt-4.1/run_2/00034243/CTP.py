import cadquery as cq
import math

main_diameter = 1.5
main_radius = main_diameter / 2
main_height = 0.1
hole_diameter = 0.1124
hole_radius = hole_diameter / 2
padding = 0.041187
hole_offset = main_radius - hole_radius - padding
s = math.sqrt(2)
positions = [
    (hole_offset / s, hole_offset / s),
    (-hole_offset / s, hole_offset / s),
    (-hole_offset / s, -hole_offset / s),
    (hole_offset / s, -hole_offset / s)
]

result = cq.Workplane('XY').circle(main_radius).extrude(main_height)
result = result.faces('>Z').workplane()
result = result.pushPoints(positions).hole(hole_diameter, main_height)
result = result.rotate((0, 0, 0), (0, 1, 0), 90)
result = result.translate((0, -main_height / 2, 0))
result.val().exportStl('CTP.stl')