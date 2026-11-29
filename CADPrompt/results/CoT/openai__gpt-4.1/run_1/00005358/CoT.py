import cadquery as cq

# Parameters
d_outer = 1.5            # Outer diameter
height = 0.01463         # Height of the ring
d_inner = 1.45232        # Inner (hole) diameter

# Create the outer cylinder
ring = cq.Workplane("XY").circle(d_outer / 2).extrude(height)
# Cut the inner hole
ring = ring.faces("<Z").workplane().hole(d_inner)

# Export to STL
ring.val().exportStl("CoT.stl")