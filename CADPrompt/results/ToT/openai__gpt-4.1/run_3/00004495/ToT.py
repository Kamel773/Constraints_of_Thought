import cadquery as cq

# Parameters
height = 0.75
outer_diameter = 0.85714
inner_diameter = 0.535714
outer_radius = outer_diameter / 2
inner_radius = inner_diameter / 2

# Create outer cylinder
outer = cq.Workplane('XY').circle(outer_radius).extrude(height)
# Cut inner hole
hollow_cylinder = outer.faces('>Z').workplane().hole(inner_diameter)

# Export as STL
hollow_cylinder.val().exportStl('ToT.stl')