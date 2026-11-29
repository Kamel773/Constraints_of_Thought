import cadquery as cq

dimension = 1.3125
radius = 0.025
hole_distance = dimension / 2 - radius
height = 0.0625
hole_height = 0.05

# Create a workplane
result = cq.Workplane('XY').rect(dimension, dimension).extrude(height).faces('<Z')

# Create holes
result = (
    result
    .hole(radius, hole_height, (hole_distance, hole_distance))
    .hole(radius, hole_height, (-hole_distance, hole_distance))
    .hole(radius, hole_height, (hole_distance, -hole_distance))
    .hole(radius, hole_height, (-hole_distance, -hole_distance))
)

# Cut out circles
result = (
    result
    .cut(cq.Workplane('XY').circle(0.5).extrude(height + 0.625))
    .cut(cq.Workplane('XY').circle(0.46875).extrude(height + 0.625))
)

# Translate the result
result = result.translate((0, 0, 0.03125))

# Export to STL
result.val().exportStl('CTP.stl')