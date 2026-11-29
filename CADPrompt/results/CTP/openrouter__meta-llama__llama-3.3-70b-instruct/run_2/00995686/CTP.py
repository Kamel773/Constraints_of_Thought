import cadquery as cq

cq.Workplane().circle(0.72675 /2).extrude(0.75).hole(cq.Workplane().circle((0.72675 /2) * 0.9).extrude(0.75)).cut(cq.Workplane().rect(0.702675, 0.702675).extrude(0.75)).val().exportStl('CTP.stl')