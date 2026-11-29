import cadquery as cq
import math

# Parameters
outer_diameter = 1.5
ring_height = 0.010714
ring_thickness = 0.171429 * 2
inner_diameter = outer_diameter - ring_thickness
hole_diameter = 0.105429
# The distance from center to hole center
hole_radius = (outer_diameter / 2) - (outer_diameter - inner_diameter) / 4

# 1. Create the 2D ring profile
ring = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
)

# 2. Extrude the ring to height
ring3d = ring.extrude(ring_height)

# 3. Create three equally spaced holes
angles_deg = [0, 120, 240]
hole_centers = [
    (
        hole_radius * math.cos(math.radians(a)),
        hole_radius * math.sin(math.radians(a))
    ) for a in angles_deg
]

holes = (
    ring3d.faces('>Z')
    .workplane()
    .pushPoints(hole_centers)
    .hole(hole_diameter)
)

# 4. Rotate by -90 degrees around Z-axis
final = holes.rotate((0, 0, 0), (0, 0, 1), -90)

# Export
final.val().exportStl("MCTS_with_CoT.stl")