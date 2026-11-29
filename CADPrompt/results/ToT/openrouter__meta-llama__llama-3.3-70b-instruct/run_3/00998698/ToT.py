# Import the necessary module
from cadquery import Assembly, Workplane

# Create a new CADQuery assembly
assembly = Assembly()

# Draw a rectangular sketch with dimensions 0.5 units by 0.433013 units
rect_sketch = Workplane().rect(0.5, 0.433013)

# Cut out four small right-angle triangles from each corner of the rectangle
oct_sketch = rect_sketch.fillet(0.05).val()

# Extrude the octagonal sketch upwards by 0.125 units
oct_extrude = oct_sketch.extrude(0.125)

# Draw two large, regular hexagons, each with a diameter of 0.5 units
hex_sketch1 = Workplane().hexagon(0.25).translate((0, 0.2165065, 0))
hex_sketch2 = Workplane().hexagon(0.25).translate((0, -0.2165065, 0))

# Extrude the hexagons outwards by 0.75 units
hex_extrude1 = hex_sketch1.extrude(-0.75)
hex_extrude2 = hex_sketch2.extrude(-0.75)

# Add the extrusions to the assembly
assembly.add(oct_extrude)
assembly.add(hex_extrude1)
assembly.add(hex_extrude2)

# Save the output with.val().exportStl("ToT.stl")
result = assembly.val()
result.exportStl("ToT.stl")