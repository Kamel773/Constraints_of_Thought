import cadquery as cq

outer_diam = 1.5
wall = 0.203459
inner_diam = outer_diam - 2 * wall
height = 0.00656

# Removed the axis argument (not supported by extrude)
result = cq.Workplane('XY').circle(outer_diam / 2).circle(inner_diam / 2).extrude(height, both=True)

result.val().exportStl('CoV.stl')