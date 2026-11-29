import cadquery as cq

# Parameters
base = 0.037173
height = 0.759401
thickness = 0.015931  # Extrusion thickness
wall = 0.015  # Assumed reasonable wall thickness for a rack

# Vertices of the right-angled triangle (at origin, base along X, height along Y)
p0 = (0, 0)
p1 = (base, 0)
p2 = (0, height)

# Sketch the outer triangle
tri = (
    cq.Workplane("XY")
    .polyline([p0, p1, p2, p0])
    .close()
)

# Offset inwards to create the hollow frame
# The offset distance must be less than half the smallest triangle altitude.
# Let's compute the maximum possible wall thickness for safety
min_altitude = min(base, height, ((base**2 + height**2)**0.5) / 2)
actual_wall = min(wall, min_altitude * 0.4)  # ensure non-overlap

hollow = tri.offset2D(-actual_wall)

# Remove the inner face to make a hollow frame
hollow_frame = (
    hollow.extrude(thickness)
)

# Export
hollow_frame.val().exportStl("MCTS.stl")