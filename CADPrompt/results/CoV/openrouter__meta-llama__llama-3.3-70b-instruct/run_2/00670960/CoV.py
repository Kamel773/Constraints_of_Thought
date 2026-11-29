import cadquery as cq

cq.Workplane('XY').box(0.75, 0.605769, 0.018035).val().exportStl('box.stl')

# Create a workplane and draw a shape
shape = (cq.Workplane('XY').moveTo(0.3028845, -0.151884).line(0.028846, 0.028846).line(0.375, 0).line(-0.028846, -0.028846).close())

# Extrude the shape to create a 3D object
result = shape.extrude(0.018035)

# Export the result as an STL file
result.val().exportStl('CoV.stl')