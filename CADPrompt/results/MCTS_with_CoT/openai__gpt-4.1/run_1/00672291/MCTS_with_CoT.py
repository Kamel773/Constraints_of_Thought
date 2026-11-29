import cadquery as cq

# Dimensions
main_length = 0.75
main_height = 0.3
main_width = 0.015
extension_width = 0.15
extension_height = main_width

# Sketch L-shaped profile on XY plane
sketch = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(main_length, 0)
    .lineTo(main_length, main_height)
    .lineTo(extension_width, main_height)
    .lineTo(extension_width, main_height - extension_height)
    .lineTo(0, main_height - extension_height)
    .close()
)

# Extrude the L-shaped sketch to form the 3D bracket
bracket = sketch.extrude(main_width)

# Fillet external edges
# Find all edges that are on the external perimeter (not internal corners)
# Use a small fillet radius for a realistic bracket
fillet_radius = 0.005
bracket = bracket.edges().fillet(fillet_radius)

# Export the result
bracket.val().exportStl("MCTS_with_CoT.stl")