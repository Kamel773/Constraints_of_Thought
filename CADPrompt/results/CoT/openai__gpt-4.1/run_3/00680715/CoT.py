import cadquery as cq

# Parameters
d_outer = 1.5
thickness = 0.203459  # Material thickness from each side
d_inner = d_outer - 2 * thickness  # Central hole diameter
height = 0.00656

# Step 1: Create the ring as a cylinder with a hole
ring = (
    cq.Workplane('XY')
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

# Step 2: Extrude (translate) along x-axis
# By default, the ring is extruded along Z, with base at Z=0 and top at Z=height
# To align the center of the ring with the midpoint of its height, we need to move it
# so that the center is at Z=height/2
ring = ring.translate((height/2, 0, 0))  # Move along x-axis by height/2

# Export to STL
ring.val().exportStl("CoT.stl")
