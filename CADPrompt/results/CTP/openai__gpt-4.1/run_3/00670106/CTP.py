import cadquery as cq
d = 1.5
h = 0.440903
r = d / 2
# The 'direction' argument is not valid for Workplane.cylinder in CadQuery 2.x.
# For x-axis orientation, create cylinder on YZ plane and use center() as needed.
result = cq.Workplane('YZ').center(0, 0).workplane(offset=0).cylinder(h, r, centered=True)
result.val().exportStl('CTP.stl')