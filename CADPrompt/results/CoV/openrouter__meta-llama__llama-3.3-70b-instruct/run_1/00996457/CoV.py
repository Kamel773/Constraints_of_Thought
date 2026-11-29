import cadquery as cq

cq.Workplane('XY').moveTo(0.260308/2, 0).circle(0.489821).moveTo(0.260308/2, 0).circle(0.489821).extrude(0.006808).val().exportStl('CoV.stl')