from cadquery import cq

# Create a new CADQuery script
result = cq.Workplane("XY").rect(0.037173, 0.759401).extrude(0.015931)
result = result.faces("<Z").fillet(0.001)
result = result.faces(">Z").fillet(0.001)

# Create a hollow right-angled triangle sketch
triangle = cq.Workplane("XY").polyline([(-0.0185865, 0), (0.0185865, 0), (0, 0.759401)]).close().extrude(0.015931)

# Cut out the inner triangle to make it hollow
result = triangle.faces("<Z").fillet(0.001).faces(">Z").fillet(0.001)

# Export the result as an STL file
result.val().exportStl("ToT.stl")