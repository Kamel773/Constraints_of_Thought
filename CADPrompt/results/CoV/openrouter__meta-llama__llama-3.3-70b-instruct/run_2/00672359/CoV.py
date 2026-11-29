import cadquery as cq

cq.Workplane('XY').rect(0.32592, 0.32592).extrude(0.023387).val().exportStl('CoV.stl')