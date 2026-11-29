import cadquery as cq
from cadquery import Workplane

# Create a sketch of a rectangle with a length of 0.875 units and a width of 0.15 units
rect = Workplane('XY').rect(0.875, 0.15)

# Extrude the sketch to a height of 1.5 units to create a solid
extruded = rect.extrude(1.5)

# Create a workplane on the top face of the extruded solid
rounded_rect = extruded.faces('>Z').edges().fillet(0.25)

# Create two small, evenly-spaced circular holes on the same side as the rounded corners
holes = Workplane('XY').moveTo(-0.425 + (-0.639071), -0.075 + (-0.639071)).circle(0.15).extrude(1.5) + Workplane('XY').moveTo(0.425 + (-0.639071), -0.075 + (-0.639071)).circle(0.15).extrude(1.5)

# Subtract the holes from the extruded rectangle with rounded corners
result = rounded_rect - holes

# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")