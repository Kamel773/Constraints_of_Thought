import cadquery as cq
result = (cq.Workplane('XY').rect(0.083333, 0.083333).edges('>Y').fillet(0.083333) - cq.Workplane('XY').rect(0.083333*2, 0.083333).extrude(0.475)) - cq.Workplane('XY').circle(0.1375/2).extrude(0.01)
result.val().exportStl('CoV.stl')