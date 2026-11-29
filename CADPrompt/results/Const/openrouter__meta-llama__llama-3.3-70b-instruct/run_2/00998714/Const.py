from cadquery import cq

dd = 0.929516

# Define the side length of the equilateral triangle
side_length = dd

# Define the diameter of the semicircular cutout
semicircle_diameter = (2/3) * side_length

# Create an equilateral triangle sketch with each side measuring 0.929516 units
triangle = cq.Sketch()
triangle.segment((0, 0), (side_length, 0))
triangle.segment((side_length, 0), (side_length/2, side_length * cq.math.sqrt(3)/2))
triangle.segment((side_length/2, side_length * cq.math.sqrt(3)/2), (0, 0), 'closed')

# Cut out a semicircle from the bottom corner of the triangle
semicircle = cq.Sketch()
semicircle.arc((side_length/2 - semicircle_diameter/2, 0), semicircle_diameter/2, 0, 180)

# Combine the triangle and semicircle sketches
result = cq.Workplane('XY').placeSketch(triangle).extrude(0.3).faces('<Z').cut(cq.Workplane('XY').placeSketch(semicircle).extrude(0.3))

# Export the result as an STL file
result.val().exportStl("Const.stl")