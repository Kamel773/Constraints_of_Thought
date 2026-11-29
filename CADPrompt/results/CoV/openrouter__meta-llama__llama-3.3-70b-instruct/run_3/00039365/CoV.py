import cadquery as cq

cq.Workplane('XY').polyline([(0.6147, 0), (1.500795, 0), (0.886095, 0.354438), (0, 0.354438), (0.6147, 0)]).close().extrude(0.425326).val().exportStl('CoV.stl')