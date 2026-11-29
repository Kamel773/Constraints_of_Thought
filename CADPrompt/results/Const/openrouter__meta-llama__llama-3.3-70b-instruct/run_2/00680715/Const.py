from cadquery import cq

# Define the outer diameter and height of the cylindrical ring
outer_diameter = 1.5
height = 0.00656

# Calculate the diameter of the central hole
hole_diameter = outer_diameter - 2*0.203459

# Create the cylindrical ring with the specified outer diameter and central hole
ring = (cq.Workplane()
    .circle(outer_diameter / 2).extrude(height)
       - cq.Workplane().circle(hole_diameter / 2).extrude(height))

# Fillet the edges of the ring after extruding
ring = ring.edges('|(Z<0.001)||(Z>-0.001)|').fillet(0.0001)

# Position the ring so that its center aligns with the midpoint of its height
final_ring = ring.translate((0,0, height / 2))

# Export the final ring as an STL file
final_ring.val().exportStl("Const.stl")