import cadquery as cq

diameter = 0.374906
height = 0.1875
radius = diameter/2
circle_center_x = diameter/2
circle_center_y = diameter*2 - 0.187124
polygon_point1_x = 0
polygon_point1_y = 0
polygon_point2_x = 0
polygon_point2_y = diameter
polygon_point3_x = (diameter*0.7) + 0.01883 - 0.0001
polygon_point3_y = diameter

result = (cq.Workplane('XY')
    .moveTo(polygon_point1_x, polygon_point1_y)
    .lineTo(polygon_point2_x, polygon_point2_y)
    .lineTo(polygon_point3_x, polygon_point3_y)
    .close()
    .extrude(height)
    .translate((0, -height/2, 0)))
result.val().exportStl('CTP.stl')