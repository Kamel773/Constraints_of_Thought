import cadquery as cq
import math

# Parameters
diameter = 0.375
radius = diameter / 2
height = 0.691189
slice_top_length = 0.208765

# Create the main cylinder
cyl = cq.Workplane('XY').circle(radius).extrude(height)

# Calculate the angle subtended by the slice at the top edge
# At the top, the slicing plane intersects the top face with a chord of length 'slice_top_length'
# Chord length formula: L = 2 * r * sin(theta/2) => theta = 2 * arcsin(L/(2*r))
if slice_top_length >= 2*radius:
    raise ValueError('The slice length cannot exceed the cylinder diameter.')
theta = 2 * math.asin(slice_top_length/(2*radius))  # in radians

# Find the endpoints of the chord on the top face
top_y = radius * math.sin(theta/2)
top_x = radius * math.cos(theta/2)
# Chord endpoints (relative to center):
# P1 = (top_x, top_y, height)
# P2 = (top_x, -top_y, height)

# Base points (opposite the chord, i.e., on the bottom face):
# We'll define a triangle going from (-radius, 0, 0) up to the two chord endpoints on the top face

# Build the slicing box (a large wedge) that will remove approximately 1/3rd of the cylinder
# We define a cutting solid that covers the unwanted region

# Slicing wedge polygon points (in the XZ plane, extruded along Y):
wedge_depth = diameter * 1.5  # Ensure it covers the cylinder

# Define the 3 points of the slicing plane in 3D
# 1: (-radius, 0, 0)    -> base, leftmost
# 2: (top_x,  top_y, height)   -> top edge, one end of chord
# 3: (top_x, -top_y, height)   -> top edge, other end of chord

# Create a large block covering the space 'to be cut'
wedge = (
    cq.Workplane('XY')
      .moveTo(-radius-0.01, 0) # Slightly outside the cylinder
      .lineTo(top_x+0.01,  top_y+0.01)
      .lineTo(top_x+0.01, -top_y-0.01)
      .close()
      .extrude(wedge_depth, both=True)
      .translate((0,0,-0.01)) # Ensure coverage in Z
)

# Subtract the wedge from the cylinder to obtain the sliced part
sliced_cyl = cyl.cut(wedge)

# Optional: rotate or move object for desired orientation (e.g., align flat face with XY plane)
# Here, we rotate so the flat face is 'down' on the XY plane
# Find the normal of the slicing plane
# The slicing plane is defined by points: (-radius,0,0), (top_x,top_y,height), (top_x,-top_y,height)
import numpy as np
p0 = np.array([-radius, 0, 0])
p1 = np.array([top_x, top_y, height])
p2 = np.array([top_x, -top_y, height])
# Vectors in the plane
v1 = p1 - p0
v2 = p2 - p0
normal = np.cross(v1, v2)
normal = normal / np.linalg.norm(normal)

# The angle between the slicing plane normal and the Z axis
z_axis = np.array([0,0,1])
angle = math.acos(np.clip(np.dot(normal, z_axis), -1.0, 1.0))
# Axis to rotate around to align normal with Z
rot_axis = np.cross(normal, z_axis)
if np.linalg.norm(rot_axis) > 1e-6:
    rot_axis = rot_axis / np.linalg.norm(rot_axis)
    # CadQuery rotate((x,y,z), angleInDeg)
    sliced_cyl = sliced_cyl.rotate((0,0,0), tuple(rot_axis), math.degrees(angle))

# Export the result
sliced_cyl.val().exportStl("CoT_RS.stl")