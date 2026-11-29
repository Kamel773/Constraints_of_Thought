import cadquery as cq

cq.Workplane('XY').rect(0.5, 0.433013).extrude(0.125).fillet(0.05).faces('<Z').workplane().circle(0.25).extrude(0.75).faces('>Z').workplane().circle(0.25).extrude(0.75).val().exportStl('CoV.stl')