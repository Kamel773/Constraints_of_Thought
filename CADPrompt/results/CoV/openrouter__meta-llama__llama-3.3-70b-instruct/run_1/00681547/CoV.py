import cadquery as cq
length = 0.043025
width =0.985934
cut_width = 0.5 * (width - 0.563939)
top_edge_length = length - 1.19693
result = cq.Workplane('XY').polyline([(-width/2, -length/2), (width/2, -length/2), (width/2 - cut_width, length/2), (width/2 - cut_width, top_edge_length/2), (-width/2 + cut_width, top_edge_length/2), (-width/2 + cut_width, length/2)])
result = result.close().extrude(1.39258)
result.val().exportStl('CoV.stl')