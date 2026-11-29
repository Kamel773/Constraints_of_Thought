from cadquery import cq

cq.Assembly = None
# Create a new CadQuery part
assy = cq.Workplane('XY').newObject([cq.Workplane('XY').rect(1, 1).extrude(1)])
# Draw a rectangular sketch with dimensions 0.5 units by 0.433013 units
rect_sketch = cq.Sketch().rect(0.5, 0.433013)
# Cut out four small right-angle triangles from each corner of the rectangle
oct_sketch = rect_sketch.cut(cq.Sketch().polyline([(0, 0), (0.125, 0), (0.125, 0.125)])
                                .mirror('X').mirror('Y'))
# Extrude the sketch upwards by a small amount, specifically 0.125 units
oct_extrude = oct_sketch.extrude(0.125)
# Draw two large, regular hexagons, each with a diameter of 0.5 units
hex_sketch1 = cq.Sketch().hex(0.25, 0.25)
hex_sketch2 = cq.Sketch().hex(0.25, -0.25)
# Extrude these hexagons outwards by 0.75 units to form two hexagonal columns
hex_extrude1 = hex_sketch1.extrude(0.75)
hex_extrude2 = hex_sketch2.extrude(0.75)
# Combine the octagonal surface and the hexagonal columns into a single object
result = oct_extrude.union(hex_extrude1).union(hex_extrude2)
# Save the output as an STL file
result.val().exportStl('CoT_RS.stl')