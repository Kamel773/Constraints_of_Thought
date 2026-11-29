import cadquery as cq

h = 0.75
# Outer diameter
d_outer = 0.533654
# Wall thickness
t_wall = 0.017308
# Hole diameter and depth
d_hole = 0.090144
hole_depth = 0.034616

# Create the main cylinder
result = (
    cq.Workplane('XY')
    .circle(d_outer / 2)
    .extrude(h)
)
# Hollow out the inside (wall thickness)
result = (
    result
    .faces('>Z')
    .workplane()
    .circle((d_outer / 2) - t_wall)
    .cutBlind(-h)
)
# Add a very thin disc to base (if needed for alignment, optional)
# This may be unnecessary, so omitted for simplicity
# Create the hole on the bottom face
result = (
    result
    .faces('<Z')
    .workplane()
    .circle(d_hole / 2)
    .cutBlind(hole_depth)
)

# Export the result as STL
result.val().exportStl('CTP.stl')