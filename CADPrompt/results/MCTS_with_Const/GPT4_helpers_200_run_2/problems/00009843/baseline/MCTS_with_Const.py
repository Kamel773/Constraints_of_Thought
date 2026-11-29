import cadquery as cq
import math
# Base rectangle parameters
base_length = 1.40217
base_width = 0.062517
base_height = 0.75
# Second rectangle parameters
second_length = 1.27174
second_width = 0.103421
second_height = 0.75
# Compute offsets for centering second rectangle on the base
second_offset_x = (base_length - second_length) / 2
second_offset_y = (base_width - second_width) / 2
# Trapezoid parameters
trap_base = 1.33696
trap_height = 0.75
trap_angle_deg = 72
trap_top = trap_base - 0.05  # top width slightly smaller than base
trap_width = second_width + 0.02  # slightly greater than second rectangle width
# The trapezoid sits on the XY plane, base at y = -trap_width/2, top at y = +trap_width/2
# Calculate the x positions for the four points
half_base = trap_base / 2
half_top = trap_top / 2
half_width = trap_width / 2
# Trapezoid points: bottom left, bottom right, top right, top left
trap_pts = [
    (-half_base, -half_width),
    (half_base, -half_width),
    (half_top, half_width),
    (-half_top, half_width)
]
# Build base
result = cq.Workplane("XY").box(base_length, base_width, base_height)
# Build second rectangle on top
result = result.faces(">Z").workplane()
result = result.center((second_length - base_length)/2, (second_width - base_width)/2)
result = result.box(second_length, second_width, second_height)
# Build trapezoid on top of second rectangle
result = result.faces(">Z").workplane()
# Center the trapezoid so that its width (Y) is centered over the second rectangle
trap_center_y = (second_width - trap_width) / 2
result = result.center(0, trap_center_y)
result = result.polyline(trap_pts).close().extrude(trap_height)
# Export the final solid
result.val().exportStl("MCTS_with_Const.stl")