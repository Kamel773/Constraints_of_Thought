import cadquery as cq
from cadquery import Workplane

# Create a rectangular sketch with dimensions 0.5 units by 0.433013 units
rect_sketch = Workplane('XY').rect(0.5, 0.433013)

# Cut out four small right-angle triangles from each corner of the rectangular sketch to create an octagonal surface
octagon_sketch = rect_sketch.fillet(0.05)

# Extrude the resulting octagonal surface upwards by 0.125 units to create a base for the hexagonal legs
base = octagon_sketch.extrude(0.125)

# Draw two large, regular hexagons, each with a diameter of 0.5 units, placed symmetrically on opposite ends of the octagonal surface
hexagon1 = Workplane('XY').moveTo(0.25, 0.2165065).polygon(6, 0.25)
hexagon2 = Workplane('XY').moveTo(-0.25, 0.2165065).polygon(6, 0.25)

# Extrude these hexagons outwards by 0.75 units to form two hexagonal columns that appear to protrude from the horizontal surface
leg1 = hexagon1.extrude(0.75)
leg2 = hexagon2.extrude(0.75)

# Combine the base and legs to form the final model
result = base.union(leg1).union(leg2)

# Export the final solid using.val().exportStl("MCTS_with_Const.stl")
result.val().exportStl("MCTS_with_Const.stl")