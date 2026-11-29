import cadquery as cq

length = 0.043025
width = 0.985934
extrude_height = 1.39258
top_edge_length = max(0, length - 1.19693)
cut_width = (width - 0.563939) / 2

if top_edge_length > 0:
    x_left = -width/2 + cut_width
    x_right = width/2 - cut_width
    y_top = length/2
    y_top_edge = y_top - top_edge_length
    pts = [
        (-width/2, -length/2),
        (width/2, -length/2),
        (x_right, y_top),
        (x_left, y_top),
        (-width/2, y_top_edge)
    ]
else:
    pts = [
        (-width/2, -length/2),
        (width/2, -length/2),
        (0, length/2)
    ]

result = cq.Workplane('XY').polyline(pts).close().extrude(extrude_height)
result.val().exportStl('CoV.stl')