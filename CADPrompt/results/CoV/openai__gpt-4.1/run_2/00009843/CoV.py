import cadquery as cq

base_length = 1.40217
base_width = 0.062517
base_height = 0.75
second_length = 1.27174
second_width = 0.050
second_height = 0.75
trap_base = 1.33696
trap_top = 1.20
trap_height = 0.75
trap_width = 0.055

# Create the base box
result = cq.Workplane('XY').box(base_length, base_width, base_height)

# Create the second box on top (removed center=True, as it's not a valid argument)
result = result.faces('>Z').workplane().box(second_length, second_width, second_height)

# Create the trapezoidal prism
trap_y = -trap_width / 2
trap_pts = [
    (-trap_base / 2, trap_y),
    (trap_base / 2, trap_y),
    (trap_top / 2, trap_height + trap_y),
    (-trap_top / 2, trap_height + trap_y)
]
result = result.faces('>Z').workplane().polyline(trap_pts).close().extrude(trap_width)

# Export the result as STL
result.val().exportStl('CoV.stl')