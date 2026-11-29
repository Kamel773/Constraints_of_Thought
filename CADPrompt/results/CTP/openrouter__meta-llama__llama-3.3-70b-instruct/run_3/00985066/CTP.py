import cadquery as cq

cq.Workplane().rect(1.175, 0.35).union(
    cq.Workplane().rect(0.05, 0.35).translate((0.5625, 0)).extrude(0.725)
).union(
    cq.Workplane().rect(0.05, 0.35).translate((0.6125, 0)).extrude(0.725)
).union(
    cq.Workplane().rect(1.175, 0.35).extrude(0.025)
).val().exportStl('CTP.stl')