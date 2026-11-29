import cadquery as cq
import math

main_diameter = 1.5
main_height = 0.1
hole_diameter = 0.1124
padding = 0.041187
main_radius = main_diameter / 2.0
offset = main_radius - (hole_diameter / 2.0) - padding
positions = [
    (offset, offset),
    (-offset, offset),
    (-offset, -offset),
    (offset, -offset)
]
main_cyl = cq.Workplane("XY").circle(main_radius).extrude(main_height)
for x, y in positions:
    main_cyl = main_cyl.faces("<Z").workplane().center(x, y).hole(hole_diameter)
main_cyl = main_cyl.rotate((0, 0, 0), (0, 0, 1), 45)
main_cyl = main_cyl.rotate((0, 0, 0), (0, 1, 0), 90)
bbox = main_cyl.val().BoundingBox()
center_x = (bbox.xmax + bbox.xmin) / 2
center_y = (bbox.ymax + bbox.ymin) / 2
center_z = (bbox.zmax + bbox.zmin) / 2
main_cyl = main_cyl.translate((-center_x, -center_y, -center_z))
main_cyl.val().exportStl("MCTS_with_CoT.stl")