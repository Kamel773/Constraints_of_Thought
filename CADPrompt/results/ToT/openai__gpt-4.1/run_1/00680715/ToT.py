import cadquery as cq

# Parameters
height = 0.00656
outer_diameter = 1.5
subtract_amount = 0.203459
inner_diameter = outer_diameter - 2 * subtract_amount

# Create the ring (cylinder with a hole)
ring = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Extrude (move) along the x-axis so that the center aligns with the midpoint of its height
# The default extrusion is along Z axis, so we need to rotate and translate accordingly
# First, rotate so the height is along the x-axis
ring = ring.rotate((0, 0, 0), (0, 1, 0), 90)
# Then, move so the center of the ring aligns with the midpoint of its height
ring = ring.translate((height / 2, 0, 0))

# Export as STL
ring.val().exportStl("ToT.stl")