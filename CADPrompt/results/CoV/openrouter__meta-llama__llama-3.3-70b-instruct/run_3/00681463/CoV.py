import cadquery as cq

cq.Workplane('XY').box(1.5, 0.004152, 0.720946).edges('>X').fillet(0.001).val().exportStl('CoV.stl')