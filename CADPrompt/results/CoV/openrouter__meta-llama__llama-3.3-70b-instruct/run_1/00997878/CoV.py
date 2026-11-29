import cadquery as cq

cq.Workplane('XY').rect(0.448905, 0.75).faces('+Z').hole(cq.Workplane('XY').rect(0.328467, 0.229927).fillet(0.01).extrude(0.136861), 0.136861).hole(cq.Workplane('XY').rect(0.328467, 0.229927).fillet(0.01).extrude(0.136861), 0.136861).val().exportStl('CoV.stl')