import cadquery as cq

length = 0.525
width = 0.75
height = 0.1125

# Create base box
base = cq.Workplane('XY').box(length, width, height)

trap_long_base = length
trap_short_base = 0.3
trap_height = height

# Trapezium points in XZ, bottom at Z=height/2, top at Z=height/2+trap_height
trap_points = [
    (-(trap_long_base/2), height/2),
    (trap_long_base/2, height/2),
    (trap_short_base/2, height/2+trap_height),
    (-(trap_short_base/2), height/2+trap_height)
]

# Start in XY (default), move to correct Z, then polyline on XZ and extrude along Y.
trapezium = (
    cq.Workplane('XY')
    .workplane(offset=height/2)
    .polyline([(x, z) for x, z in trap_points])
    .close()
    .extrude(width)
)

# Move trapezium in Y to align with the box (since extrusion is along Y)
trapezium = trapezium.translate((0, 0, 0))

# Combine the base and the trapezium
result = base.union(trapezium)

# Export as STL
result.val().exportStl('CoV.stl')