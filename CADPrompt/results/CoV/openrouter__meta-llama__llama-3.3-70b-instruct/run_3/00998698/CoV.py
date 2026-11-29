import cadquery as cq

cq.Workplane('XY').rect(0.5, 0.433013).fillet(0.05).extrude(0.125).val().exportStl('CoV_1.stl')
cq.Workplane('XY').moveTo(-0.25, -0.2165065).polygon(6, 0.25).extrude(0.75).val().exportStl('CoV_2.stl')
cq.Workplane('XY').moveTo(0.25, -0.2165065).polygon(6, 0.25).extrude(0.75).val().exportStl('CoV_3.stl')
# combine all the shapes into one
result = (cq.Workplane('XY').rect(0.5, 0.433013).fillet(0.05).extrude(0.125) 
         + cq.Workplane('XY').moveTo(-0.25, -0.2165065).polygon(6, 0.25).extrude(0.75) 
         + cq.Workplane('XY').moveTo(0.25, -0.2165065).polygon(6, 0.25).extrude(0.75))
result.val().exportStl("CoV.stl")