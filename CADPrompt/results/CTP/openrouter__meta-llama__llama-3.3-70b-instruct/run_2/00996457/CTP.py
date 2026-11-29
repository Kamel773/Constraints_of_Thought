import cadquery as cq

cq.Workplane('XY').moveTo(0.130154, 0).circle(0.489821).moveTo(-0.130154, 0).circle(0.489821).moveTo(0.130154, 0).circle(0.319623).moveTo(-0.130154, 0).circle(0.319623).extrude(0.006808).val().exportStl('CTP.stl')