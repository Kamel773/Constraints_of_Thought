import cadquery as cq

# Create a rectangle
rect = cq.Workplane('XY').rect(0.120604, 0.051687)
# Create a triangle and position it below the rectangle
trap = cq.Workplane('XY').polyline([(0, 0), (0.051687, 0), (0.0258435,0.1)]).close()
trap = trap.extrude(0.75)
# Combine the rectangle and the triangle
result = rect.union(trap)
# Export the result to STL file
result.val().exportStl('CoV.stl')