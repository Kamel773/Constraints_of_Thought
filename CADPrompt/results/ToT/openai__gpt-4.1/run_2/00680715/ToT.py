import cadquery as cq

# Parameters
outer_diameter = 1.5
height = 0.00656
subtract_value = 0.203459
inner_diameter = outer_diameter - 2 * subtract_value

# Create the ring (centered at origin)
ring = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .circle(inner_diameter/2)
    .extrude(height)
)

# Extrude along x-axis and position the ring so that its center is at the midpoint of its height
# By default, extrude goes along +Z; to extrude along X, we can use Workplane('YZ')
ring_x = (
    cq.Workplane("YZ")
    .circle(outer_diameter/2)
    .circle(inner_diameter/2)
    .extrude(height)
    .translate((height/2, 0, 0))  # move so center aligns with midpoint of height on x-axis
)

# Export STL
ring_x.val().exportStl("ToT.stl")