from cadquery import cq

cq = cq
# Create the first rectangle
rect1 = (cq.Workplane("XY")
           .rect(0.0625, 0.75)
           .extrude(0.0034))
# Create the second rectangle
rect2 = (cq.Workplane("XY")
           .rect(0.75, 0.0625)
           .extrude(0.0034)
           .translate((0, 0.75, 0)))
# Combine the two rectangles
result = rect1.union(rect2)
# Export the result to an STL file
result.val().exportStl("ToT.stl")