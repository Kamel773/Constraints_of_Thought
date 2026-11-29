import cadquery as cq

cq.Workplane('XY').polyline([(0, 0.117823), (0.75, 0.16366), (0.75, 0.340821 - 0.16366), (0, 0.340821 - 0.117823)]).close().extrude(0.031444).val().exportStl('CoV.stl')