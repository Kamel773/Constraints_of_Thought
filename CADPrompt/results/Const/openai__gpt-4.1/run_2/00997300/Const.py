import cadquery as cq
import math

# Main cylinder dimensions
cylinder_diameter = 1.5
cylinder_height = 0.375

# Central hole dimensions
central_hole_diameter = 0.1875

# Peripheral holes dimensions and pattern
peripheral_hole_diameter = 0.1125
hole_offset_radius = 0.24375
num_peripheral_holes = 3

# Create main cylinder
result = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)

# Cut central hole
result = result.faces("<Z").workplane(centerOption='CenterOfMass').hole(central_hole_diameter)

# Calculate positions of the three peripheral holes in a triangular pattern
angles_deg = [0, 120, 240]
for angle_deg in angles_deg:
    angle_rad = math.radians(angle_deg)
    x = hole_offset_radius * math.cos(angle_rad)
    y = hole_offset_radius * math.sin(angle_rad)
    result = result.faces("<Z").workplane(centerOption='CenterOfMass').pushPoints([(x, y)]).hole(peripheral_hole_diameter)

# Export to STL
result.val().exportStl("Const.stl")