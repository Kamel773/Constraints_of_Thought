import cadquery as cq
import math

# Step 1: Define base length and height
base_length = 0.150756  # length of the base of the triangle
height = 1.5            # height from base to apex
extrude_height = 0.188445  # extrusion height

# Step 2: Calculate coordinates for an isosceles triangle with base nearly 90° base angles
# Place base horizontally, centered at origin on XY plane
# Base endpoints:
x1, y1 = -base_length / 2, 0
x2, y2 = base_length / 2, 0

# The apex must be almost directly above the center. Since the triangle is isosceles and base angles ~90°,
# the apex's x coordinate will be very close to the center (0), and y will be 'height' above the base.
# Let's compute the apex x offset:
# Let theta be the (large) base angle, nearly 90°
theta = math.radians(89.5)  # slightly less than 90°
# The distance from base center to apex along x is: dx = (height) * tan(90° - theta)
dx = height * math.tan(math.radians(90) - theta)  # This will be a very small offset

# Apex coordinates (x3, y3):
x3 = 0 + dx
# y3 is height above base (which is at y=0)
y3 = height

# Step 3: Create the triangle in the XY plane
triangle_pts = [
    (x1, y1),
    (x2, y2),
    (x3, y3)
]

tri_profile = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
)

# Step 4: Extrude the triangle along Z axis
tresult = tri_profile.extrude(extrude_height)

# Export as STL
# Uncomment the next line to export when running locally
tresult.val().exportStl("Const.stl")