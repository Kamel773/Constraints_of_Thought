import cadquery as cq
import math

# Parameters
y_height = 0.722001
base_bottom = 0.628103
base_top = 0.240157
base_angle_deg = 70.0
extrude_thickness = 0.011084
center_shift = 0.009237
final_left_shift = 0.018474

# Calculate the x-coordinates for the bottom and top bases
# Bottom base is centered at (0,0), extends from -base_bottom/2 to +base_bottom/2
# Top base is horizontally centered and shifted right by 'center_shift'
# The y-coordinate of top base is at y = height
y0 = 0.0

x0_left = -base_bottom/2.0
x0_right = base_bottom/2.0

x1_left = -base_top/2.0 + center_shift
x1_right = base_top/2.0 + center_shift

y1 = y_height

# Define the points of the trapezoid in order (counterclockwise)
points = [
    (x0_left, y0),      # Bottom left
    (x0_right, y0),     # Bottom right
    (x1_right, y1),     # Top right
    (x1_left, y1)       # Top left
]

# Create the sketch and extrude
plate = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
    .extrude(extrude_thickness)
    .translate((-final_left_shift, 0, 0))
)

# Export the result
plate.val().exportStl("ToT.stl")