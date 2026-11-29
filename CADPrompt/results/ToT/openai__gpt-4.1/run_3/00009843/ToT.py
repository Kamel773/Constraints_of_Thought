import cadquery as cq
import math

# Dimensions for first rectangle (base)
base_length = 1.40217
base_width = 0.062517
base_height = 0.75

# Second rectangle (middle)
middle_length = 1.27174
middle_width = 0.103421
middle_height = 0.75

# Trapezoid (top)
trap_base_length = 1.33696            # bottom base of trapezoid
trap_top_length = 1.25                # slightly smaller than base
trap_height = 0.75
trap_width = 0.12                      # width (y-direction), slightly more than middle_width
trap_angle_deg = 72
trap_angle_rad = math.radians(trap_angle_deg)

# Helper: Calculate y-offsets
base_to_middle_z = base_height
middle_to_trap_z = middle_height

# Create the base rectangle
result = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height, centered=(True, True, False))
)

# Middle rectangle, centered on base, on top
result = (
    result
    .faces(">Z").workplane()
    .box(middle_length, middle_width, middle_height, centered=(True, True, False))
)

# Construct the isosceles trapezoid profile on XY at Z = base_height + middle_height
trap_z = base_height + middle_height

def trapezoid_profile(base, top, height):
    dx = (base - top) / 2
    # Start from bottom left, go counterclockwise
    pts = [
        (-base/2, -height/2),   # bottom left
        (base/2, -height/2),    # bottom right
        (top/2, height/2),      # top right
        (-top/2, height/2)      # top left
    ]
    return pts

trap_profile = trapezoid_profile(trap_base_length, trap_top_length, trap_height)

# Place the trapezoid on top of the middle rectangle, extrude along Y (width), centered
result = (
    result
    .faces(">Z").workplane()
    .center(0, 0)  # already centered
    .polyline(trap_profile)
    .close()
    .extrude(trap_width, both=True)  # both=True to center
)

# Export as STL
result.val().exportStl("ToT.stl")