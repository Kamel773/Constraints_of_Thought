import cadquery as cq
import math

# Dimensions
outer_diameter = 1.5
inner_diameter = outer_diameter - 0.342858  # 1.157142
ring_height = 0.010714
hole_diameter = 0.105429

# Calculate radius for hole placement
ring_width = (outer_diameter - inner_diameter)
hole_radius = outer_diameter/2 - ring_width/4  # 0.8285715

# Sketch ring profile
ring = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .circle(inner_diameter/2)
    .extrude(ring_height)
)

# Calculate hole positions (triangular pattern, 3 holes)
hole_positions = []
for i in range(3):
    angle = i * (2*math.pi/3)  # 0, 120, 240 degrees
    x = hole_radius * math.cos(angle)
    y = hole_radius * math.sin(angle)
    hole_positions.append((x, y))

# Cut the holes
for (x, y) in hole_positions:
    ring = (
        ring.faces('>Z')
        .workplane(centerOption='CenterOfMass')
        .pushPoints([(x, y)])
        .hole(hole_diameter)
    )

# Rotate the object -90 degrees around the Z-axis
ring = ring.rotate((0,0,0), (0,0,1), -90)

# Export to STL
ring.val().exportStl("MCTS.stl")