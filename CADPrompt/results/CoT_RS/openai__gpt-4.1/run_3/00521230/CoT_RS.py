import cadquery as cq

# Cylinder parameters
diameter = 0.02262
height = 0.75
radius = diameter / 2

# Hole parameters
hole_diameter = 0.015476
hole_radius = hole_diameter / 2

# Edge distances for holes (from bottom face for bottom holes, from top for top hole)
hole1_top_dist = 0.004167  # distance from top edge (for top hole)
hole2_bottom_dist = 0.123228  # distance from bottom edge (for bottom hole)
hole3_bottom_dist = 0.06399   # distance from bottom edge (for bottom hole)

# Compute Z positions of holes along the axis
hole1_z = height/2 - hole1_top_dist  # near the top
hole2_z = -height/2 + hole2_bottom_dist  # near the bottom
hole3_z = -height/2 + hole3_bottom_dist  # also near the bottom

# For visual clarity, space bottom holes at 120 deg intervals
import math
angle_sep = 120  # degrees

# Start cylinder
obj = cq.Workplane("XY").circle(radius).extrude(height)

# Add holes
# Top hole at 0 deg
obj = (
    obj.faces('>Z').workplane(centerOption='CenterOfBoundBox', origin=(0,0,hole1_z - height/2))
      .hole(hole_diameter)
)

# Bottom holes at 120 deg apart on the periphery
for i, (z, angle_deg) in enumerate(zip([hole2_z, hole3_z], [0, angle_sep])):
    # Place holes radially at outer edge
    x = (radius - hole_radius - 1e-4) * math.cos(math.radians(angle_deg))
    y = (radius - hole_radius - 1e-4) * math.sin(math.radians(angle_deg))
    obj = (
        obj.faces('>Z').workplane(centerOption='CenterOfBoundBox', origin=(x, y, z - height/2))
          .hole(hole_diameter)
    )

# Optional: Rotate so the cylinder is horizontal (aligned with X axis), and move to origin
obj = obj.rotate((0,0,0), (1,0,0), 90)
obj = obj.translate((0,0,0))

# Export STL
obj.val().exportStl('CoT_RS.stl')