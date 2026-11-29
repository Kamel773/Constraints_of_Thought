import cadquery as cq
import math

# Step 1: Define outer diameter and height
outer_diameter = 1.5
height = 0.010714

# Step 2: Compute inner diameter
ring_thickness = 0.171429
inner_diameter = outer_diameter - 2 * ring_thickness  # 1.5 - 0.342858

# Step 3: Create the ring by subtracting inner cylinder from outer cylinder
outer_cyl = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)
inner_cyl = cq.Workplane("XY").circle(inner_diameter / 2).extrude(height)
ring = outer_cyl.cut(inner_cyl)

# Step 4: Define hole diameter
hole_diameter = 0.105429

# Step 5: Compute the radius for the hole centers
radius_holes = (outer_diameter / 2) - ((outer_diameter - inner_diameter) / 4)

# Step 6: Position three holes at 120-degree intervals
hole_angles_deg = [0, 120, 240]
hole_centers = [
    (
        radius_holes * math.cos(math.radians(angle)),
        radius_holes * math.sin(math.radians(angle))
    )
    for angle in hole_angles_deg
]

# Step 7: Cut the three holes through the ring
# Fix: Use a planar face selector for Workplane, such as ("top") or ("-Z")
for center in hole_centers:
    ring = ring.faces("<Z").workplane(centerOption="CenterOfMass").center(center[0], center[1]).hole(hole_diameter, height)

# Step 8: Rotate the final object -90 degrees around Z axis
ring = ring.rotate((0,0,0), (0,0,1), -90)

# Export as STL
ring.val().exportStl("Const.stl")