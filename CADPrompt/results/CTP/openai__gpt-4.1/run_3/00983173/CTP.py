import cadquery as cq

square_side = 1.3125
plate_thickness = 0.0625
hole_diameter = 0.05
hole_radius = hole_diameter / 2
hole_offset = 0.125
cyl_outer_diameter = 1.0
cyl_outer_radius = cyl_outer_diameter / 2
cyl_inner_diameter = 0.9375
cyl_inner_radius = cyl_inner_diameter / 2
cyl_height = 0.6875
z_offset = 0.03125

# The 'center' argument is not valid in cadquery.rect(), so just omit it: rectangles are always centered
plate = cq.Workplane('XY').rect(square_side, square_side).extrude(plate_thickness)

holes = [
    (sx * (square_side / 2 - hole_offset), sy * (square_side / 2 - hole_offset))
    for sx in (1, -1) for sy in (1, -1)
]
plate = plate.faces('>Z').workplane().pushPoints(holes).hole(hole_diameter)

cyl = (
    cq.Workplane('XY')
    .circle(cyl_outer_radius)
    .circle(cyl_inner_radius)
    .extrude(cyl_height)
)

result = plate.union(cyl)
result = result.translate((0, 0, z_offset))
result.val().exportStl('CTP.stl')