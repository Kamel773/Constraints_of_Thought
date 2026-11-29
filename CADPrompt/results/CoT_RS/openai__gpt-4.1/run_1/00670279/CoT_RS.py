import cadquery as cq

# Parameters
d_outer = 1.5  # Outer diameter
reduction = 0.013033  # Reduction from both sides
d_inner = d_outer - 2 * reduction  # Inner diameter
height = 0.26068  # Height of the ring

# Create the outer cylinder (ring base)
ring = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)  # Extrude along Z axis by default
)

# Export the result to STL
ring.val().exportStl("CoT_RS.stl")