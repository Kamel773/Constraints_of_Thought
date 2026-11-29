import cadquery as cq
result = cq.Workplane().polygon(8, 1.00328).extrude(0.271665).rotate(cq.Vector(0,0,1), 22.4).rotate(cq.Vector(1,0,0), -90, center=(0,0,0)).translate((-0.176576, 0, 0.286546))
result.val().exportStl('CTP.stl')