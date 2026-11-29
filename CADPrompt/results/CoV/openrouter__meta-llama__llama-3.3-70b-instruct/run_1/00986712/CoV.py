import cadquery as cq

result = cq.Workplane('XY').rect(0.875, 0.15).extrude(1.5)
result = result.edges().fillet(0.25)
result = result.faces('<Z').workplane().center(0.21875, 0.075).hole(0.3)
result = result.faces('<Z').workplane().center(0.65625, 0.075).hole(0.3)
result.val().exportStl('CoV.stl')