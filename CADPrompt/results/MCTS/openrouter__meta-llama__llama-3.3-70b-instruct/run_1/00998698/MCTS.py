# Import the necessary module
from cadquery import cq

# Create a rectangular sketch with dimensions 0.5 units by 0.433013 units
rect_sketch = cq.Sketch()
rect_sketch.rect(0.5, 0.433013)

# Cut out four small right-angle triangles from each corner of the rectangular sketch to create an octagonal surface
oct_sketch = rect_sketch
oct_sketch = oct_sketch.vertices()
oct_sketch = cq.Sketch()
for v in rect_sketch.vertices():
    # Add lines to the sketch using the vertex coordinates
    oct_sketch.vertex(v.point).lineTo(v.point + cq.Vector(-0.05, -0.05))
    oct_sketch.vertex(v.point).lineTo(v.point + cq.Vector(0.05, -0.05))
    oct_sketch.vertex(v.point).lineTo(v.point + cq.Vector(-0.05, 0.05))
    oct_sketch.vertex(v.point).lineTo(v.point + cq.Vector(0.05, 0.05))

# Extrude the octagonal surface upwards by 0.125 units to create the horizontal surface of the inverted desk
result = oct_sketch.extrude(0.125)

# Draw two large, regular hexagons, each with a diameter of 0.5 units, placed symmetrically on opposite ends of the octagonal surface
hex1 = cq.Sketch()
hex1.hexagon(0.25)
hex1 = hex1.translate((0, 0.2165065))

hex2 = cq.Sketch()
hex2.hexagon(0.25)
hex2 = hex2.translate((0, -0.2165065))

# Extrude these hexagons outwards by 0.75 units to form two hexagonal columns that appear to protrude from the horizontal surface
leg1 = hex1.extrude(-0.75)
leg2 = hex2.extrude(-0.75)

# Combine all the features into a single object
result = result.union(leg1)
result = result.union(leg2)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")