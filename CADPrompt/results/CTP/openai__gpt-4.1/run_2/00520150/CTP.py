import cadquery as cq

length = 0.75
width = 0.75
height = 0.1875
thickness = 0.1875

# Create two rectangles, extrude them, then union the solids
rect1 = cq.Workplane('XY').rect(length, thickness, forConstruction=False).extrude(height)
rect2 = cq.Workplane('XY').rect(thickness, width, forConstruction=False).extrude(height)

result = rect1.union(rect2)

result.val().exportStl('CTP.stl')