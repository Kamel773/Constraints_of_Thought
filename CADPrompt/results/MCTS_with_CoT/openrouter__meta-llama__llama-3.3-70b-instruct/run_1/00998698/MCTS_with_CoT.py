import cadquery as cq
# Create a rectangular sketch with dimensions 0.5 units by 0.433013 units
rect_sketch = cq.Workplane('XY').rect(0.5, 0.433013).extrude(0.01)
# Cut out four small right-angle triangles from each corner of the rectangular sketch to create an octagonal surface
oct_sketch = rect_sketch.fillet(0.05)
# Extrude the octagonal surface upwards by 0.125 units
oct_extrude = oct_sketch.extrude(0.125 - 0.01)
# Draw two large, regular hexagons, each with a diameter of 0.5 units, placed symmetrically on opposite ends of the octagonal surface
hex1 = cq.Workplane('XY').polygon(6, 0.25).center((0.25, 0.2165065, 0)).extrude(0.75)
hex2 = cq.Workplane('XY').polygon(6, 0.25).center((-0.25, -0.2165065, 0)).extrude(0.75)
# Combine all the solids
table = oct_extrude.union(hex1).union(hex2)
# Export the final solid using.val().exportStl("MCTS_with_CoT.stl")
table.val().exportStl("MCTS_with_CoT.stl")