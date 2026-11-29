from cadquery import cq

# Create a rectangular sketch with specified dimensions
rect_sketch = cq.Workplane("XY").rect(0.5, 0.433013)

# Extrude the rectangle upwards by a small amount to create a solid
rect_extrude = rect_sketch.extrude(0.01)

# Fillet the edges of the rectangular solid to create an octagonal surface
oct_sketch = rect_extrude.fillet(0.01)

# Extrude the octagonal sketch upwards by a small amount
oct_extrude = oct_sketch.extrude(0.125 - 0.01)

# Draw two large, regular hexagons with specified diameter
hex_sketch1 = cq.Workplane("XY").polygon(6, 0.25).center((0.25, 0.2165065, 0))
hex_sketch2 = cq.Workplane("XY").polygon(6, 0.25).center((0.25, -0.2165065, 0))

# Place the hexagons symmetrically on opposite ends of the octagonal surface
hex_sketch = hex_sketch1.union(hex_sketch2)

# Extrude the hexagons outwards to form two hexagonal columns
hex_extrude = hex_sketch.extrude(-0.75)

# Combine the octagonal surface and the hexagonal columns
result = oct_extrude.union(hex_extrude)

# Export the result as an STL file
result.val().exportStl("Const.stl")