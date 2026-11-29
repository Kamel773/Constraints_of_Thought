import cadquery as cq

# Parameters
d_outer = 1.5  # Outer diameter
thickness = 0.203459
height = 0.00656

d_inner = d_outer - 2 * thickness  # Central hole diameter

# 1. Sketch two concentric circles on the XY plane
doc = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
)

# 2. Extrude the area between the two circles to the ring height
ring = doc.extrude(height)

# 3. Rotate the entire ring about the Y axis by 90 deg to align with X axis
ring = ring.rotate((0, 0, 0), (0, 1, 0), 90)

# 4. Translate the ring so that its center aligns with the midpoint of its height
# After rotation, the ring's center is offset by height/2 along the x axis, so move back by height/2
offset_x = -height / 2
ring = ring.translate((offset_x, 0, 0))

# Export to STL
ring.val().exportStl("MCTS.stl")