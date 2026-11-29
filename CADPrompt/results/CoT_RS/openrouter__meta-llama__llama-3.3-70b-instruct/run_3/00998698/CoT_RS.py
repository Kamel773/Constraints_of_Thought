from cadquery import cq

# Draw a rectangular sketch with dimensions 0.5 units by 0.433013units
rect_sketch = cq.Sketch().rect(0.5, 0.433013)

# Cut out four small right-angle triangles to create an octagonal surface
oct_sketch = rect_sketch
for i in range(4):
    oct_sketch = oct_sketch.faces().fillet(5)
    oct_sketch = oct_sketch.vertices().fillet(0.05)

# Extrude this sketch upwards by a small amount, specifically 0.125 units
oct_extrude = oct_sketch.extrude(0.125)

# Draw two large, regular hexagons, each with a diameter of 0.5 units
hex_sketch1 = cq.Sketch().polygon(6,0.25)
hex_sketch1 = hex_sketch1.translate((0.25, 0.2165065, 0))

hex_sketch2 = cq.Sketch().polygon(6,0.25)
hex_sketch2 = hex_sketch2.translate((-0.25, 0.2165065, 0))

# Extrude these hexagons outwards by0.75 units to form two hexagonal columns
hex_extrude1 = hex_sketch1.extrude(0.75)
hex_extrude2 = hex_sketch2.extrude(-0.75)

# Combine the octagonal surface and hexagonal columns into a single assembly
result = oct_extrude.union(hex_extrude1).union(hex_extrude2)
result.val().exportStl("CoT_RS.stl")