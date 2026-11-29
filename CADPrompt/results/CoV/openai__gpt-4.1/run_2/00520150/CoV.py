import cadquery as cq

# Create the first rectangle and extrude it
rect1 = cq.Workplane('XY').rect(0.75, 0.1875).extrude(0.1875)
# Create the second rectangle and extrude it
rect2 = cq.Workplane('XY').rect(0.1875, 0.75).extrude(0.1875)
# Union the two extruded solids
result = rect1.union(rect2)
# Export the result as STL
result.val().exportStl('CoV.stl')