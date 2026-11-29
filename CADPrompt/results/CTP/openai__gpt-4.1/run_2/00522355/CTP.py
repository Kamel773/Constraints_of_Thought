import cadquery as cq

outer_radius = 0.533654 / 2
wall_thickness = 0.017308
inner_radius = outer_radius - wall_thickness
height = 0.75
hole_diameter = 0.090144
hole_radius = hole_diameter / 2
hole_depth = 0.034616

# Create the base hollow cylinder
result = (
    cq.Workplane('XY')
    .circle(outer_radius)
    .circle(inner_radius)
    .extrude(height)
)
# Select the top face (highest Z)
result = result.faces('>Z').workplane()
# Cut the central hole from the top face
result = result.circle(hole_radius).cutBlind(-hole_depth)

result.val().exportStl('CTP.stl')