import cadquery as cq
import math

# Parameters
outer_diameter = 1.5
ring_height = 0.010714
ring_wall = 0.171429 * 2  # 0.342858
inner_diameter = outer_diameter - ring_wall  # 1.157142
hole_diameter = 0.105429

# Step 1: Create outer cylinder (ring boundary)
ring = cq.Workplane("XY").circle(outer_diameter/2).extrude(ring_height)

# Step 2: Hollow out the ring by subtracting an inner cylinder
ring = ring.cut(
    cq.Workplane("XY").circle(inner_diameter/2).extrude(ring_height)
)

# Step 3: Calculate placement radius for holes (between inner and outer edge)
hole_radius = outer_diameter/2 - (outer_diameter - inner_diameter)/4
#   = 0.75 - (0.342858)/4 = 0.75 - 0.0857145 = 0.6642855

# Step 4 & 5: Create and subtract 3 holes (120 degrees apart)
for i in range(3):
    angle_deg = i * 120
    angle_rad = math.radians(angle_deg)
    x = hole_radius * math.cos(angle_rad)
    y = hole_radius * math.sin(angle_rad)
    ring = ring.cut(
        cq.Workplane("XY")
        .center(x, y)
        .circle(hole_diameter/2)
        .extrude(ring_height)
    )

# Step 6: Rotate the object by -90 degrees around Z
ring = ring.rotate((0,0,0), (0,0,1), -90)

# Export
ring.val().exportStl("Const.stl")