from cadquery import cq

# Define the dimensions of the trapezium's bottom and top lengths
bottom_length = 0.628103
(top_length := 0.240157)

# Specify the height of the trapezium
height = 0.722001

# Determine the base angle of the trapezium in radians
import math
base_angle = math.radians(70)

# Create the isosceles trapezium sketch using the defined dimensions and angle
trapezium_sketch = (
    cq.Sketch()
   .segment((0, height), (bottom_length / 2, 0))
   .segment((bottom_length / 2, 0), (bottom_length / 2 - (bottom_length - top_length) / 2, height))
   .segment((bottom_length / 2 - (bottom_length - top_length) / 2, height), (-bottom_length / 2 + (bottom_length - top_length) / 2, height))
   .segment((-bottom_length / 2 + (bottom_length - top_length) / 2, height), (-bottom_length / 2, 0))
   .segment((-bottom_length / 2, 0), (0, height), 'closed')
)

# Center the top edge horizontally and apply a slight rightward shift
trapezium_sketch = trapezium_sketch.translate((0.009237, 0))

# Extrude the trapezium sketch to form the 3D plate
plate = trapezium_sketch.extrude(0.011084)

# Translate the extruded plate to the left for proper centering
final_plate = plate.translate((-0.018474, 0, 0))

# Save the output
final_plate.val().exportStl('Const.stl')