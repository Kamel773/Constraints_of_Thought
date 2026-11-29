import cadquery as cq

cq.Workplane('XY').rect(0.875, 0.15).extrude(1.5).faces('<Z').fillet(0.25).hole(0.3, 0.3/2+ (-0.639071), (0.875 - 0.3)/2 + (-0.639071)).hole(0.3, 0.3/2+ (-0.639071), (0.875 + 0.3)/2+ (-0.639071)).val().exportStl('CTP.stl')