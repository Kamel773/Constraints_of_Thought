import cadquery as cq

# Create a workplane
result = cq.Workplane('XY').rect(0.477273, 0.2727275)

# Extrude the rectangle to create a 3D object
result = result.extrude(0.75)

# Create a new workplane and draw a triangle
triangle = (cq.Workplane('XY').moveTo(0.136364, 0.2727275).lineTo(0.340909, 0.2727275).lineTo(0.238636, 0).close())

# Combine the 3D object and the triangle
result = result.union(triangle.extrude(0.75))

# Export the result as an STL file
result.val().exportStl('CoV.stl')