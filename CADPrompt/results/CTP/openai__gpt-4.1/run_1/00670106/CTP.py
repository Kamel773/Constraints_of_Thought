import cadquery as cq
# Create a cylinder on the XY plane, centered in all directions
result = cq.Workplane('XY').cylinder(height=0.440903, radius=0.75, centered=(True, True, True))
# Export the result as STL
result.val().exportStl('CTP.stl')