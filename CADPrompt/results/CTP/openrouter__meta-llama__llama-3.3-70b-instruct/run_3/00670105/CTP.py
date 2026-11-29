import cadquery as cq

cq.Workplane().rect(0.477273, 0.2727275).extrude(0.75).union(
    cq.Workplane().moveTo(0.136364, 0).lineTo(0.204545, 0).lineTo(0.102273, 0.2727275).close().extrude(0.75)
).val().exportStl('CTP.stl')