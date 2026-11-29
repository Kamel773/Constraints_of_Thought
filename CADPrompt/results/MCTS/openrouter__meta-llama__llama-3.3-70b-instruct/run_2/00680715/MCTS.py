from cadquery import cq

cq = cq

# Define the outer diameter and height of the ring
outer_diameter = 1.5
height = 0.00656

# Calculate the central hole diameter
central_hole_diameter = outer_diameter - 2 * 0.203459

# Sketch a circle with an outer diameter and a central hole diameter
ring = (cq.Workplane("XY").circle(outer_diameter / 2).extrude(height).faces("+Z").workplane().circle(central_hole_diameter / 2).cutThruAll())

# Position the resulting cylindrical ring so that its center aligns with the midpoint of its height along the x-axis
ring = ring.translate((0, 0, -height / 2))

# Save the output as an STL file
ring.val().exportStl("MCTS.stl")