import cadquery as cq

cq.Workplane('XY').rect(0.333333, 0.083333).union(cq.Workplane('XY').rect(0.666667, 0.083333).translate((0, -0.083333, 0)).extrude(0.083333)).extrude(0.083333).val().exportStl('CTP.stl')