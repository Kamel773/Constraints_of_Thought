import cadquery as cq

# Parameters
cyl_diameter = 0.02262
cyl_height = 0.75
hole_diameter = 0.015476
hole_radius = hole_diameter / 2

# Edge offsets
hole1_offset_from_top = 0.004167  # Near top edge
hole2_offset_from_bottom = 0.123228  # Near bottom edge
hole3_offset_from_bottom = 0.06399   # Slightly closer in from bottom

# Main cylinder
cylinder = cq.Workplane("XY").circle(cyl_diameter/2).extrude(cyl_height)

# Hole positions (all holes go through the cylinder, perpendicular to axis)
hole1_z = cyl_height - hole1_offset_from_top  # From bottom
hole2_z = hole2_offset_from_bottom
hole3_z = hole3_offset_from_bottom

# Hole directions
# For visual clarity, arrange holes at 120 degrees apart
angles = [0, 120, 240]
hole_positions = [hole1_z, hole2_z, hole3_z]

result = cylinder
for idx, (angle, zpos) in enumerate(zip(angles, hole_positions)):
    # Place hole on the X axis, rotate for each hole
    wp = result.faces("<Z").workplane(offset=zpos).transformed(rotate=(0,0,angle))
    result = wp.hole(hole_diameter)

# Optional: Rotate so that main cylinder axis is along Y (for orientation)
result = result.rotate((0,0,0), (1,0,0), 90)

# Export
result.val().exportStl("MCTS_with_CoT.stl")