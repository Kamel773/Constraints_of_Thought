import cadquery as cq
import math

# Parameters
rect_length = 0.75
rect_width = 0.605769
thickness = 0.018035

trapezium_base = 0.375
trapezium_leg = 0.028846
base_angle_deg = 45
extrude_height = thickness

# Offset trapezium center slightly to the right (say +0.02 units)
trapezium_center_offset_x = 0.02
trapezium_center_x = 0 + trapezium_center_offset_x
trapezium_center_y = rect_width/2

# The longer base of the trapezium is at the bottom (attached to rectangle)
base_left_x = trapezium_center_x - trapezium_base/2
base_right_x = trapezium_center_x + trapezium_base/2
base_y = trapezium_center_y

# The legs go up and inwards at base_angle_deg
angle_rad = math.radians(base_angle_deg)
dx_leg = trapezium_leg * math.cos(angle_rad)
dy_leg = trapezium_leg * math.sin(angle_rad)

left_base = (base_left_x, base_y)
right_base = (base_right_x, base_y)
left_top = (base_left_x + dx_leg, base_y + dy_leg)
right_top = (base_right_x - dx_leg, base_y + dy_leg)

# Rectangle points
bl = (-rect_length/2, -rect_width/2)
tl = (-rect_length/2, rect_width/2)
tr = (rect_length/2, rect_width/2)
br = (rect_length/2, -rect_width/2)

# Build the wire points in order
points = [
    bl,               # bottom left
    tl,               # top left
    left_base,        # trapezium base left
    left_top,         # trapezium left top
    right_top,        # trapezium right top
    right_base,       # trapezium base right
    tr,               # top right
    br,               # bottom right
    bl                # close the loop
]

# The CQ API: .polyline(points).close() returns a face, we must extrude that face
wire = cq.Workplane("XY").polyline(points).close()
solid = wire.extrude(extrude_height)

# Export as STL
solid.val().exportStl("Const.stl")