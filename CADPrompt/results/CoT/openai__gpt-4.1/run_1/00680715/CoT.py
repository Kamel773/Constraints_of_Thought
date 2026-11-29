import cadquery as cq

# Parameters
total_height = 0.00656  # Height along z-axis (thickness of the ring)
outer_diameter = 1.5
subtract_amount = 0.203459
inner_diameter = outer_diameter - 2 * subtract_amount  # Central hole diameter

# Create the ring as a thin cylinder, then subtract the central hole
ring = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(total_height)
)

# Extrude the ring along the x-axis
# Since CadQuery extrudes along the Z axis by default, to 'extrude along x',
# rotate the object so that the height is along the x-axis
ring_x = ring.rotate((0, 0, 0), (0, 1, 0), 90)

# Position the ring so that its center aligns with the midpoint of its height (along x)
# After rotation, the object extends from x=0 to x=total_height.
# To center at x=total_height/2, move by -total_height/2 along x
ring_centered = ring_x.translate((-total_height/2, 0, 0))

# Export as STL
ring_centered.val().exportStl("CoT.stl")
