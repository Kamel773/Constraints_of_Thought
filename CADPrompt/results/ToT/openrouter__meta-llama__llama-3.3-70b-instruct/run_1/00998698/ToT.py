from cadquery import cq

# Create a new CADQuery assembly
assy = cq.Assembly()

# Draw a rectangular sketch with dimensions 0.5 units by 0.433013 units
rect_sketch = cq.Sketch()
rect_sketch.rect(0.5, 0.433013)

# Cut out four small right-angle triangles from each corner of the rectangle
oct_sketch = rect_sketch
oct_sketch = oct_sketch.vertices().fillet(0.05)

# Extrude the sketch upwards by 0.125 units
oct_extrude = oct_sketch.extrude(0.125)

# Draw two large, regular hexagons, each with a diameter of 0.5 units
hex_sketch1 = cq.Sketch()
hex_sketch1.hexagon(0.25)
hex_sketch1 = hex_sketch1.translate((0.25, 0.2165065, 0))

hex_sketch2 = cq.Sketch()
hex_sketch2.hexagon(0.25)
hex_sketch2 = hex_sketch2.translate((-0.25, 0.2165065, 0))

# Extrude the hexagons outwards by 0.75 units
hex_extrude1 = hex_sketch1.extrude(-0.75)
hex_extrude2 = hex_sketch2.extrude(-0.75)

# Combine the octagonal surface and the hexagonal columns
result = oct_extrude.union(hex_extrude1).union(hex_extrude2)

# Save the output as an STL file
result.val().exportStl("ToT.stl")