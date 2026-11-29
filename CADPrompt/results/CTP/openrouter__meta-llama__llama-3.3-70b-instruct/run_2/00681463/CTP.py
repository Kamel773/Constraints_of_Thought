import cadquery as cq
result = cq.Workplane().rect(1.5, 0.004152).extrude(0.720946)
# The fillet operation is not working because the radius is too large for the given geometry.
# We need to reduce the fillet radius or increase the size of the rectangle.
result = result.fillet(0.0001)  # reduced fillet radius
result.val().exportStl('CTP.stl')