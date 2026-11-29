import cadquery as cq

# Parameters
d_outer = 1.5         # Outer diameter
height = 0.01463      # Height of the ring
d_inner = 1.45232     # Inner diameter (hole)

# Create the outer cylinder (full ring)
ring = cq.Workplane("XY").circle(d_outer/2).extrude(height)

# Cut the inner hole
ring = ring.faces("<Z").workplane().hole(d_inner)

# Export as STL
ring.val().exportStl("CoT_RS.stl")