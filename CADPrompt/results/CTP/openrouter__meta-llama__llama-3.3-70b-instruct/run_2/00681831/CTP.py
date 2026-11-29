import cadquery as cq

cq.Workplane().circle(0.4779765).extrude(0.295686).cut(cq.Workplane().rect(0.163062, 0.257265).extrude(0.01)).translate((0, 0.147843, -0.272116)).val().exportStl('CTP.stl')