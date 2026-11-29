import cadquery as cq

width = 1.30586
rect_height = 0.616516
tri_height = 0.639244
cut_base = 0.019678
cut_height = 0.101205
thickness = 0.023051
rot_angle = -90.0
center_x = 0.605354
center_y = -0.75
center_z = 0

poly_pts = [
    (0, 0),
    (width, 0),
    (width, rect_height),
    (width/2, rect_height+tri_height),
    (0, rect_height)
]

cut1 = [
    (0, 0),
    (cut_base, 0),
    (0, cut_height)
]

cut2 = [
    (width, 0),
    (width-cut_base, 0),
    (width, cut_height)
]

wp = cq.Workplane('XY')

# The base must be a face/solid before cut can be used
profile = wp.polyline(poly_pts).close().consolidateWires().toPending().extrude(thickness)

# cut_tri* should be a WORKPLANE containing a solid to cut
cut_tri1 = cq.Workplane('XY').polyline(cut1).close().consolidateWires().toPending().extrude(thickness*2)
cut_tri2 = cq.Workplane('XY').polyline(cut2).close().consolidateWires().toPending().extrude(thickness*2)

shape = profile.cut(cut_tri1).cut(cut_tri2)

result = shape.rotate((0,0,0),(0,0,1),rot_angle).translate((center_x-width/2, center_y-((rect_height+tri_height)/2), center_z+thickness/2))

result.val().exportStl('CTP.stl')