import cadquery as cq

length = 0.848067
rect_w = 0.197368
circ1_d = 0.157782
circ2_d = 0.196626
hole_d = 0.094737
thickness = 0.03
half_len = length / 2

# The 'rect' method does not have a 'center' argument; it is centered by default.
s = (
    cq.Workplane('XY')
    .moveTo(-half_len, 0).circle(circ1_d / 2)
    .moveTo(half_len, 0).circle(circ2_d / 2)
    .moveTo(0, 0).rect(length, rect_w)  # removed center=True
    .extrude(thickness)
)

result = (
    s.faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .pushPoints([(-half_len, 0), (half_len, 0)])
    .hole(hole_d)
)

result.val().exportStl('CoV.stl')