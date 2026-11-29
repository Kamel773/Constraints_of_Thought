import cadquery as cq

# Parameters
height = 0.75
outer_diameter = 0.85714
inner_diameter = 0.535714

# Create the hollow cylinder
result = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Export as STL
result.val().exportStl('ToT.stl')