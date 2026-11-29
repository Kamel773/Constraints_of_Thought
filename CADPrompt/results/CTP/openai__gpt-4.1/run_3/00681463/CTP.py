import cadquery as cq

length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.0015  # Reduced to be smaller than half the minimum box dimension

# The fillet radius must not be larger than half the minimum box dimension (width)
# Otherwise, fillet cannot be constructed resulting in 'BRep_API: command not done' error

result = (
    cq.Workplane('XY')
    .box(length, width, height, centered=(True, True, True))
    .edges('|X')
    .fillet(fillet_radius)
)

result.val().exportStl('CTP.stl')