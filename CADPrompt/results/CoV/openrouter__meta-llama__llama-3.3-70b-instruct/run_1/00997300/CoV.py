import cadquery as cq

cq.Workplane('XY').cylinder(0.375, 0.75).faces('>Z').hole(0.09375).faces('>Z').hole(0.05625).faces('>Z').hole(0.05625).faces('>Z').hole(0.05625).val().exportStl('CoV.stl')