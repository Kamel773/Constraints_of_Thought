import cadquery as cq
import math

# Dimensions for the first rectangle
base_length = 1.40217
base_width = 0.062517
base_height = 0.75

# Dimensions for the second rectangle (inset, slightly smaller left/right)
second_length = 1.27174
second_width = 0.103421
second_height = 0.75

# Trapezoid parameters
trap_base = 1.33696                 # base width (bottom, attached to 2nd rectangle)
trap_top = trap_base - 0.06         # 'slightly smaller than the base'
trap_height = 0.75
trap_angle_deg = 72                 # angle between base and side
trap_length = second_length          # match the second rectangle's length

# Start the base rectangle
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Add the second rectangle on top, centered so sides are inset
second_offset_x = (base_length - second_length) / 2
second_offset_y = (base_width - second_width) / 2
# --- FIX: Select only one face to work on (avoid ValueError: Selected faces must be co-planar)
result = (
    result
    .faces("+Z")
    .val()                 # <-- Select ONLY the top face as a Face object
)

result = (
    cq.Workplane(obj=result)
    .center(0, 0)
    .rect(second_length, second_width)
    .extrude(second_height)
)

# Trapezoid coordinates (centered at (0,0))
def trapezoid_points(length_x, base_y, top_y):
    """
    Returns a list of 4 points [(x, y), ...] for a vertical isosceles trapezoid: 
    bottom base at y = -base_y/2, top base at y = +top_y/2
    """
    return [
        (-length_x/2, -base_y/2),  # bottom left
        (length_x/2, -base_y/2),   # bottom right
        (length_x/2, top_y/2),     # top right
        (-length_x/2, top_y/2),    # top left
    ]

trap_base_y = trap_base
trap_top_y = trap_top
trap_length_x = trap_length
trap_pts = trapezoid_points(trap_length_x, trap_base_y, trap_top_y)

# The Z position for the workplane is base_height + second_height
trap_base_z = base_height + second_height

# Select only the TOP face of the latest extrusion (second rectangle)
# So we avoid the error: Selected faces must be co-planar.
trap_face = (
    result
    .faces("+Z")
    .val()
)

result = (
    cq.Workplane(obj=trap_face)
    .center(0, 0)
    .polyline(trap_pts)
    .close()
    .extrude(trap_height)
)

# Export as STL
result.val().exportStl("MCTS.stl")