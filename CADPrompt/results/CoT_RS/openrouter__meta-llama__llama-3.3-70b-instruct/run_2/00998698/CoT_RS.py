
# Import the CadQuery library
from cadquery import cq

# Create a new CadQuery assembly is not necessary for this example
# assembly = cq.Assembly()

# Draw a rectangular sketch with dimensions 0.5 units by 0.433013units
rect_sketch = cq.Sketch()
rect_sketch.rect(0.5, 0.433013)

# Cut out four small right-angle triangles to create an octagonal surface
oct_sketch = rect_sketch
oct_sketch = oct_sketch.vertices().fillet(0.05)

# Extrude the sketch upwards by 0.125 units
oct_extrude = cq.Workplane('XY').placeSketch(oct_sketch).extrude(0.125)

# Draw two large, regular hexagons, each with a diameter of 0.5 units
hex_sketch = cq.Sketch()
hex_sketch.regularPolygon(6, 0.25 * 2) # corrected to provide diameter

# Place the hexagons symmetrically on opposite ends of the octagonal surface
hex1 = cq.Workplane('XY').placeSketch(hex_sketch).extrude(0.75)
hex2 = cq.Workplane('XY').placeSketch(hex_sketch).translate((0, 0, 0.5)).extrude(0.75)

# Combine the octagonal surface and the two hexagonal columns
result = oct_extrude.union(hex1).union(hex2)

# Save the output with .val().exportStl("CoT_RS.stl")
result.val().exportStl("CoT_RS.stl")