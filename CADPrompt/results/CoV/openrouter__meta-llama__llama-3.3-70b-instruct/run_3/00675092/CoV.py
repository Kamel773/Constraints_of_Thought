import cadquery as cq

# Create a new workplane in the XZ plane
result = cq.Workplane('XZ')

# Draw a line from the origin to (1, 0)
result = result.line(1, 0)

# Draw a line from the current position to (1, 1)
result = result.line(0, 1)

# Draw a line from the current position to (0, 0)
result = result.line(-1, -1)

# Close the shape to form a triangle
result = result.close()

# Extrude the shape by03units in the Y direction
result = result.extrude(0.03)

# Calculate the center of the bounding box
center = result.val().BoundingBox().center

# Translate the result so that its center is at the origin
result = result.translate((0, -center.y, 0))

# Export the result as an STL file
result.val().exportStl('CoV.stl')