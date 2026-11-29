import cadquery as cq

length = 0.74999
width = 0.73843
height = 0.11078
fillet_radius = 0.038

# 1. Draw rectangle
# 2. Extrude to solid
# 3. Fillet vertical edges
# 4. Fillet top/bottom face vertices before extrusion if needed
# The error was that .vertices().fillet() was called before extrude, which means it was filleting sketch vertices (not valid)

result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
    .edges('|Z')  # vertical edges
    .fillet(fillet_radius)
)

result.val().exportStl('CTP.stl')