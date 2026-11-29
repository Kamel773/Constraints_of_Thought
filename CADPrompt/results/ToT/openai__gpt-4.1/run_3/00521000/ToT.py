import cadquery as cq
import math

# Parameters
outer_diameter = 1.5
height = 0.010714
thickness = 0.171429  # (outer_diameter - inner_diameter) / 2
inner_diameter = outer_diameter - 2 * thickness
hole_diameter = 0.105429

# Calculate hole radius for positioning
hole_radius = (outer_diameter / 2) - ((outer_diameter - inner_diameter) / 4)

# Create ring
ring = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Calculate positions for three holes in triangular formation
hole_positions = []
for i in range(3):
    angle = math.radians(120 * i)  # 0, 120, 240 degrees
    x = hole_radius * math.cos(angle)
    y = hole_radius * math.sin(angle)
    hole_positions.append((x, y))

# Cut holes
for (x, y) in hole_positions:
    ring = ring.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints([(x, y)]).hole(hole_diameter)

# Rotate the object by -90 degrees around Z-axis
ring = ring.rotate((0, 0, 0), (0, 0, 1), -90)

# Export to STL
ring.val().exportStl("ToT.stl")