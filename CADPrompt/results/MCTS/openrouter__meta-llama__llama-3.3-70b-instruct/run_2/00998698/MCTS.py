from cadquery import cq

# Create a rectangular sketch with dimensions 0.5 units by 0.433013 units
rect_sketch = cq.Sketch()
rect_sketch.rect(0.5, 0.433013)

# Cut out four small right-angle triangles from each corner of the rectangular sketch to create an octagonal surface
oct_sketch = rect_sketch.vertices()
new_oct_sketch = [
    cq.Sketch().polygon(6, 0.25, forConstruction=True).translate((0.25, 0.1085065)),
    cq.Sketch().polygon(6, 0.25, forConstruction=True).translate((0.25, -0.1085065)),
    cq.Sketch().polygon(6, 0.25, forConstruction=True).translate((-0.25, 0.1085065)),
    cq.Sketch().polygon(6, 0.25, forConstruction=True).translate((-0.25, -0.1085065))
]

# Extrude the octagonal surface upwards by 0.125 units to create the horizontal surface of the inverted desk
result = cq.Workplane('XY').placeSketch(new_oct_sketch[0]).extrude(0.125)
result = result.faces('<Z').workplane().placeSketch(new_oct_sketch[1]).extrude(0.125)
result = result.faces('<Z').workplane().placeSketch(new_oct_sketch[2]).extrude(0.125)
result = result.faces('<Z').workplane().placeSketch(new_oct_sketch[3]).extrude(0.125)

# Draw two large, regular hexagons, each with a diameter of 0.5 units, placed symmetrically on opposite ends of the octagonal surface
hex1 = cq.Sketch().polygon(6, 0.25, forConstruction=True).translate((0, 0.2165065))
hex2 = cq.Sketch().polygon(6, 0.25, forConstruction=True).translate((0, -0.2165065))

# Extrude these hexagons outwards by 0.75 units to form two hexagonal columns that appear to protrude from the horizontal surface
result = result.faces('<Z').workplane().placeSketch(hex1).extrude(0.75)
result = result.faces('<Z').workplane().placeSketch(hex2).extrude(0.75)

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")