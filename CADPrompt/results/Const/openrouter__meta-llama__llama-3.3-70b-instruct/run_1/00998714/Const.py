# Import the necessary module
from cadquery import cq
import math

# Step 1: Create an equilateral triangle sketch with specific dimensions
side_length = 0.929516
angle = 60

# Step 2: Specify the orientation of the triangle
orientation = 'downwards'

# Step 3: Calculate the diameter of the semicircular cutout
diameter = (2/3) * side_length

# Step 4: Cut out a semicircle from the bottom corner of the triangle
semicircle_diameter = diameter
position = 'bottom_corner'

# Step 5: Extrude the sketch to a specific height
height = 0.3
operation = 'extrude'

# Create the triangle sketch
triangle = (cq.Sketch()
             .segment((0, 0), (side_length, 0))
             .segment((side_length, 0), (side_length/2, math.sqrt(3)/2*side_length))
             .segment((side_length/2, math.sqrt(3)/2*side_length), (0, 0)))

# Cut out the semicircle from the bottom corner of the triangle
semicircle = (cq.Sketch()
               .arc((side_length/2 - semicircle_diameter/2, -semicircle_diameter/2),
                   (side_length/2 + semicircle_diameter/2, -semicircle_diameter/2),
                   (side_length/2, -semicircle_diameter)))

# Cut out the semicircle from the triangle sketch
result = cq.Workplane('XY').placeSketch(triangle).subtract(cq.Workplane('XY').placeSketch(semicircle))

# Extrude the sketch to a specific height
result = result.extrude(height)

# Export the result as an STL file
result.val().exportStl('Const.stl')