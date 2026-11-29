import cadquery as cq

# Parameters
height = 0.26068
outer_diameter = 1.5
reduction = 0.013033 * 2  # reduction from both sides
inner_diameter = outer_diameter - reduction

# Create the ring
ring = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)  # Removed 'dir' argument
)

# Export as STL
ring.val().exportStl("ToT.stl")