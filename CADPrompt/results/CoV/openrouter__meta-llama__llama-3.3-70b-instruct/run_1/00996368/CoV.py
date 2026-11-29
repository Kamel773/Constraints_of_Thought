import cadquery as cq

# Create a new workplane
result = cq.Workplane('XY').rect(0.399631, 0.091591).extrude(0.1)

# Fillet the edges of the result
filleted_result = result.edges('>X').fillet(0.01)

# Create a new workplane offset from the filleted result
semi_hex = filleted_result.workplane(offset=0).moveTo(0, 0).lineTo(0.188808, 0).lineTo(0.188808/2, 0.086).lineTo(0, 0.086).close().extrude(0.1)

# Union the result with the semi-hexagon
combined = filleted_result.union(semi_hex)

# Export the result to an STL file
combined.val().exportStl('CoV.stl')