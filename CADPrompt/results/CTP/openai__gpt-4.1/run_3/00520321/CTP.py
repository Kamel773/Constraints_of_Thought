import cadquery as cq

prism_length = 1.23418
prism_width = 0.617188
prism_height = 0.75
cylinder_height = 0.140625
cylinder_diameter = 0.380469
cylinder_radius = cylinder_diameter / 2
cylinder_padding = 0.118359
offset_x = prism_length / 2 - cylinder_padding - cylinder_radius

# The box() method uses center (bool) in older versions of cadquery, but axis and combine in recent versions. Let's assume center parameter is not valid. By default, box is centered on XY, so use combine=False to return the solid for boolean operations.
base = cq.Workplane('XY').box(prism_length, prism_width, prism_height)

# Create the first cylinder
cyl1 = (cq.Workplane('XY')
        .workplane(offset=-prism_height/2 - cylinder_height/2)
        .center(offset_x, 0)
        .circle(cylinder_radius)
        .extrude(cylinder_height))

# Second cylinder on the opposite side
cyl2 = (cq.Workplane('XY')
        .workplane(offset=-prism_height/2 - cylinder_height/2)
        .center(-offset_x, 0)
        .circle(cylinder_radius)
        .extrude(cylinder_height))

# Union the features together
result = base.union(cyl1).union(cyl2)

# Export to STL
result.val().exportStl('CTP.stl')