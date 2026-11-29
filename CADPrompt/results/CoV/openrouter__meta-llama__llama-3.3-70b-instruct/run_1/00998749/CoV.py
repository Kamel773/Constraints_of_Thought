import cadquery as cq

cq.Workplane('XY').rect(0.440093, 0.143395).extrude(0.143395).faces('>Z').rect(0.382387, 0.0716975).cut/thru(all=True).fillet(0.017381).val().exportStl('CoV.stl')