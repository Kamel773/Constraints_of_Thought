import cadquery as cq
import math

# Parameters
diam_cyl = 0.02262
height_cyl = 0.75
diam_hole = 0.015476
# Distances from edge for the holes (distance from outer edge to hole center along radial direction)
hole_top_dist_from_edge = 0.004167  # near top
hole_bot1_dist_from_edge = 0.123228 # near bottom (further from edge)
hole_bot2_dist_from_edge = 0.06399  # near bottom (closer to edge)

radius_cyl = diam_cyl / 2

# Compute radial positions for holes (from center)
hole_top_r = radius_cyl - hole_top_dist_from_edge
hole_bot1_r = radius_cyl - hole_bot1_dist_from_edge
hole_bot2_r = radius_cyl - hole_bot2_dist_from_edge

# Create the main cylinder
result = cq.Workplane("XY").circle(radius_cyl).extrude(height_cyl)

# Hole positions (angles in degrees)
hole_angles = [0, 120, 240]  # Distribute holes around the cylinder

# Hole heights (Z positions)
hole_top_z = height_cyl - 0.05  # Near the top, slight offset so hole is not right at the edge
hole_bot_z = 0.05  # Near the bottom, slight offset

# Place one hole near the top
angle = hole_angles[0]
x_top = hole_top_r * math.cos(math.radians(angle))
y_top = hole_top_r * math.sin(math.radians(angle))
result = result.faces("<Z").workplane(offset=hole_top_z).center(x_top, y_top).hole(diam_hole)

# Place the two holes near the bottom at different radii
# First bottom hole (further from edge)
angle = hole_angles[1]
x_bot1 = hole_bot1_r * math.cos(math.radians(angle))
y_bot1 = hole_bot1_r * math.sin(math.radians(angle))
result = result.faces(">Z").workplane(offset=-hole_bot_z).center(x_bot1, y_bot1).hole(diam_hole)

# Second bottom hole (closer to edge)
angle = hole_angles[2]
x_bot2 = hole_bot2_r * math.cos(math.radians(angle))
y_bot2 = hole_bot2_r * math.sin(math.radians(angle))
result = result.faces(">Z").workplane(offset=-hole_bot_z).center(x_bot2, y_bot2).hole(diam_hole)

# Optional: rotate and translate the final assembly for orientation (example: lay on side)
# For demonstration, rotate 90 deg about X so cylinder lays along Y axis
result = result.rotate((0,0,0), (1,0,0), 90)

# Export as STL
result.val().exportStl("MCTS.stl")