import cadquery as cq

cq.Workplane
length = 0.75 - 0.083333
result = cq.Workplane('XY').rect(0.333333, 0.083333)
result = result.union(cq.Workplane('XY').rect(0.083333, 0.333333).translate((0.333333, 0, 0)).extrude(0.01)) # Adding a small extrusion to create a solid
result = result.extrude(length)
result.val().exportStl('CoV.stl')