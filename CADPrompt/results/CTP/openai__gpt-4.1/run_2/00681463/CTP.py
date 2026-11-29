import cadquery as cq

length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.0015  # Fillet radius must be smaller than half the smallest box dimension

# The fillet radius cannot be larger than half the width, which is 0.004152/2 = 0.002076. 
# Using a much smaller value to be safe.

result = (
    cq.Workplane('XY')
    .box(length, width, height)
    .edges('|X')
    .fillet(fillet_radius)
)

result.val().exportStl('CTP.stl')