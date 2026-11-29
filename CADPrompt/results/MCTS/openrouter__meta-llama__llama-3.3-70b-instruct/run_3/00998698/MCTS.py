# Import the necessary module
from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.5 units by 0.433013 units as the base of the inverted desk.
rect_sketch = cq.Sketch()
rect_sketch.rect(0.5, 0.433013)

# Step 2: Cut out four small right-angle triangles from each corner of the rectangular sketch to create an octagonal surface.
oct_sketch = cq.Sketch()

# Define the points for the triangles
p1 = (-0.25, -0.2165065)
p2 = (0.25, -0.2165065)
p3 = (0.25, 0.2165065)
p4 = (-0.25, 0.2165065)

# Cut out the triangles
oct_sketch.move((0, 0)) # start at the origin
oct_sketch.line(*p1) 
oct_sketch.line((0, -0.2165065)) 
oct_sketch.line(*p2)
oct_sketch.line((0.25, 0))
oct_sketch.line(*p3)
oct_sketch.line((0, 0.2165065))
oct_sketch.line(*p4)
oct_sketch.line((-0.25, 0))
oct_sketch.close()

# Step 3: Extrude the octagonal surface upwards by 0.125 units to create the horizontal surface of the inverted desk.
horizontal_surface = oct_sketch.extrude(0.125)

# Draw two large, regular hexagons, each with a diameter of 0.5 units, placed symmetrically on opposite ends of the octagonal surface.
hex1 = cq.Sketch()
hex1.hexagon(0.25)
hex1 = hex1.translate((0, 0.2165065))

hex2 = cq.Sketch()
hex2.hexagon(0.25)
hex2 = hex2.translate((0, -0.2165065))

# Extrude these hexagons outwards by 0.75 units to form two hexagonal columns that appear to protrude from the horizontal surface.
hex_column1 = hex1.extrude(-0.75)
hex_column2 = hex2.extrude(-0.75)

# Combine all the parts into a single object
result = horizontal_surface.union(hex_column1).union(hex_column2)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")