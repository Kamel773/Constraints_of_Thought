import cadquery as cq
result = cq.Workplane('XY').polyline([(0.6147, 0), (1.500795, 0), (0.886095, 0.354438), (0, 0.354438)]).close().extrude(0.425326)
center_x = (0.6147 + 0.886095) / 2
center_y = 0.354438 / 2
square = cq.Workplane('XY').rect(0.306589, 0.25874).center(center_x, center_y)
result = result.cut(square.extrude(-0.425326))
result.val().exportStl('CoV.stl')