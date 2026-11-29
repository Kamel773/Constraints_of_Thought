import cadquery as cq

# Parameters
total_height = 0.26068
outer_diameter = 1.5
reduction = 0.013033
inner_diameter = outer_diameter - 2 * reduction  # reduction from both sides

# Create the outer cylinder (ring)
ring = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(total_height, both=False)  # extrudes along +Z by default
)

# Export as STL
ring.val().exportStl('CoT_RS.stl')
