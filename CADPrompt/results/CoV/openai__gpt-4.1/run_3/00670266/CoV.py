import cadquery as cq

length = 1.08869
width = 0.870954
height = 0.108869
fillet_radius = 0.217746
hole_dia = 0.195965
hole_offset_left = 0.228625

# Create base rectangle and extrude
wp = cq.Workplane('XY')
base = wp.rect(length, width).extrude(height)

# Fillet the four vertical edges (edges at the vertical sides)
# The original filter '|Y and (>Z)' is invalid here as fillet fails if the fillet radius is too large for the edge length
# Safer to select only vertical edges, which are parallel to Z axis, and fillet if the radius allows
# Get only vertical edges
vertical_edges = base.edges('|Z')
# Only fillet if the radius is less than half the minimum of height or width, else fillet will fail
max_allowed_radius = min(width, length, height) / 2
use_fillet_radius = min(fillet_radius, max_allowed_radius - 1e-5)  # epsilon to avoid touch
base = vertical_edges.fillet(use_fillet_radius)

# Calculate hole center position: x offset from left, y just below the fillet
left_x = -length / 2
hole_center_x = left_x + hole_offset_left
hole_center_y = (width / 2) - fillet_radius - (hole_dia / 2)

# Add the hole on the top face
base = base.faces('>Z').workplane().center(hole_center_x, hole_center_y).hole(hole_dia)

# Export as STL
base.val().exportStl("CoV.stl")