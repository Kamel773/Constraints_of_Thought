import cadquery as cq
import math
# Step 1: Draw a rectangular sketch with dimensions 0.5 units by 0.433013 units.
rect_sketch = cq.Workplane('XY').rect(0.5, 0.433013)
# Step 2: Cut out four small right-angle triangles from each corner of the rectangular sketch to create an octagonal surface.
# Create an octagon with the same dimensions as the rectangle, with each side being equal and the internal angles being 135 degrees.
octagon_side = 0.5 / (1 + math.sqrt(2))
angle = math.pi / 4
x1 = octagon_side * math.cos(angle)
y1 = octagon_side * math.sin(angle)
points = [(x1, y1), (-x1, y1), (-x1, -y1), (x1, -y1), (octagon_side, 0), (-octagon_side, 0), (-x1, y1), (x1, y1)]
octagon_sketch = cq.Workplane('XY').polyline(points).close()
# Step 3: Extrude the octagonal surface upwards by 0.125 units.
octagon_extruded = octagon_sketch.extrude(0.125)
# Step 4: Draw two large, regular hexagons, each with a diameter of 0.5 units, placed symmetrically on opposite ends of the octagonal surface.
hex_radius = 0.25
hex_points = []
for i in range(6):
    angle = 2 * math.pi / 6 * i
    x = hex_radius * math.cos(angle)
    y = hex_radius * math.sin(angle)
    hex_points.append((x, y))
hex_sketch1 = cq.Workplane('XY').polyline(hex_points).close().translate((0, 0.216506, 0))
hex_sketch2 = cq.Workplane('XY').polyline(hex_points).close().translate((0, -0.216506, 0))
# Extrude the hexagons outwards by 0.75 units to form two hexagonal columns.
hex_extruded1 = hex_sketch1.extrude(0.75)
hex_extruded2 = hex_sketch2.extrude(0.75)
# Combine the octagonal surface and the two hexagonal columns.
result = octagon_extruded.union(hex_extruded1).union(hex_extruded2)
result.val().exportStl("MCTS_with_CoT.stl")