from cadquery import cq

# Create a new CadQuery assembly
ring = cq.Workplane("XY").circle(0.75).extrude(0.26068)

# Create a central hole with a diameter reduced by 0.013033 units from both sides of the outer diameter
hole_diameter = 1.5 - 2 * 0.013033
ring = ring.faces("+Z").fillet(0.01)
ring = ring.faces("-Z").fillet(0.01)
ring = ring.faces("+Z").hole(hole_diameter / 2)

# Extrude the ring along the y-axis
ring = ring.translate((0, 0, 0))

# Save the output as an STL file
ring.val().exportStl("CoT_RS.stl")