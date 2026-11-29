import cadquery as cq
import math

# Parameters
outer_diameter = 1.5
height = 0.010714
ring_thickness = 0.342858  # 0.171429 * 2
inner_diameter = outer_diameter - ring_thickness
hole_diameter = 0.105429

# Calculate the radius for hole centers
radius_holes = (outer_diameter / 2) - ((outer_diameter - inner_diameter) / 4)

# Angles for triangular formation (120 degrees apart)
hole_angles = [0, 120, 240]

# Start with the ring
ring = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Add holes
for angle_deg in hole_angles:
    angle_rad = math.radians(angle_deg)
    x = radius_holes * math.cos(angle_rad)
    y = radius_holes * math.sin(angle_rad)
    ring = (
        ring.faces("<Z").workplane(centerOption="CenterOfMass")
        .center(x, y)
        .hole(hole_diameter)
    )

# Rotate the object -90 degrees around Z-axis
final_obj = ring.rotate((0, 0, 0), (0, 0, 1), -90)

# Export STL
final_obj.val().exportStl("CoT_RS.stl")
