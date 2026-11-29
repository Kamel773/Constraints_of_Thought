import cadquery as cq

cyl_diameter = 0.02262
cyl_height = 0.75
hole_diameter = 0.015476
hole_top_offset = 0.004167
hole_bottom_outer_offset = 0.123228
hole_bottom_inner_offset = 0.06399

# The 'centered' argument is not valid for extrude(), so we omit it (default is 'centered' for extrude)
result = (
    cq.Workplane('XY')
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)  # Removed 'centered=True'
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(0, 0)
    .hole(hole_diameter, depth=cyl_diameter)
    .faces('<Z')
    .workplane(centerOption='CenterOfMass')
    .center(0, 0)
    .pushPoints([(0, 0)])
    .transformed(offset=(0, 0, hole_bottom_outer_offset))
    .hole(hole_diameter, depth=cyl_diameter)
    .faces('<Z')
    .workplane(centerOption='CenterOfMass')
    .center(0, 0)
    .pushPoints([(0, 0)])
    .transformed(offset=(0, 0, hole_bottom_inner_offset))
    .hole(hole_diameter, depth=cyl_diameter)
)

result.val().exportStl('CTP.stl')