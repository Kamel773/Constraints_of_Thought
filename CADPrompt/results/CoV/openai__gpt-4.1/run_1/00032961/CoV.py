import cadquery as cq

length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357
semi_rad = width / 2

# Create a slot profile using slot2D, then extrude
result = (
    cq.Workplane('XY')
    .slot2D(length, width)
    .extrude(thickness)
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .pushPoints([(-length / 2 + semi_rad, 0), (length / 2 - semi_rad, 0)])
    .hole(hole_dia)
)

result.val().exportStl('CoV.stl')