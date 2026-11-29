import cadquery as cq

main_dia = 1.5
main_height = 0.1
hole_dia = 0.1124
pad = 0.041187
main_rad = main_dia / 2
offset = main_rad - hole_dia / 2 - pad
coords = [
    (offset, offset),
    (offset, -offset),
    (-offset, offset),
    (-offset, -offset)
]

result = cq.Workplane('XY').circle(main_dia / 2).extrude(main_height)
for x, y in coords:
    result = result.faces('>Z').workplane().center(x, y).hole(hole_dia, main_height)

result = result.rotate((0, 0, 0), (0, 0, 1), 45)
result = result.rotate((0, 0, 0), (0, 1, 0), 90)
result = result.translate((0, 0, -main_height / 2))

result.val().exportStl('CoV.stl')