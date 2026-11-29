import cadquery as cq

square_size = 1.3125
square_thickness = 0.0625
hole_diameter = 0.05
hole_offset = 0.125

cyl_outer_dia = 1.0
cyl_inner_dia = 0.9375
cyl_height = 0.6875

z_translate = 0.03125

base = (
    cq.Workplane("XY")
    .rect(square_size, square_size)
    .extrude(square_thickness)
)

half = square_size / 2
positions = [
    (half - hole_offset, half - hole_offset),
    (-(half - hole_offset), half - hole_offset),
    (-(half - hole_offset), -(half - hole_offset)),
    (half - hole_offset, -(half - hole_offset))
]

base = base.faces("+Z").workplane()
base = base.pushPoints(positions).hole(hole_diameter)

cyl = (
    cq.Workplane("XY")
    .circle(cyl_outer_dia / 2)
    .circle(cyl_inner_dia / 2)
    .extrude(cyl_height)
)

cyl_z = square_thickness / 2 - cyl_height / 2
cyl = cyl.translate((0, 0, cyl_z))

assembly = base.union(cyl)

result = assembly.translate((0, 0, z_translate))

result.val().exportStl("MCTS_with_Const.stl")
