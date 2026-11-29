import cadquery as cq
import math

book_length = 0.46077
book_width = 0.75
book_thickness = 0.048077
book_angle = 210
angle_rad = math.radians(book_angle - 180)

# The 'rect' method does not have a 'center' argument in recent CadQuery versions. 'rect' is always centered at the workplane origin unless 'forConstruction' is used.
rect1 = (
    cq.Workplane('XY')
    .moveTo(book_length / 2, 0)
    .rect(book_length, book_width)
    .extrude(book_thickness)
)

rect2 = (
    cq.Workplane('XY')
    .moveTo(-book_length / 2, 0)
    .rect(book_length, book_width)
    .workplane(offset=0)
    .transformed(rotate=(0, angle_rad * 180 / math.pi, 0), offset=(book_length, 0, 0))
    .extrude(book_thickness)
)

result = rect1.union(rect2)
result.val().exportStl('CTP.stl')