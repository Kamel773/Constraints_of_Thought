import cadquery as cq

# Parameters
total_height = 0.56371
height1 = 0.242143  # First half height
height2 = 0.321568  # Second half height
hole_dia1 = 0.332143  # First half hole diameter
hole_dia2 = 0.728571  # Second half hole diameter
outer_dia = hole_dia1  # Outer diameter is not explicitly given, so assume same as first hole diameter (pipe wall is zero)

# If the pipe is intended to have an outer wall, but only the inner (hole) diameters are specified, we need to make an assumption.
# Here, since only hole diameters are given and outer diameters are said to be the same as hole diameters, the pipe will be a thin shell with no wall.

# Build first segment (small hole)
pipe = (
    cq.Workplane("XY")
    .circle(outer_dia/2)
    .circle(hole_dia1/2)
    .extrude(height1)
)

# Build second segment (large hole) on top
pipe = (
    pipe
    .faces("+Z")
    .workplane()
    .circle(outer_dia/2)
    .circle(hole_dia2/2)
    .extrude(height2)
)

# Export to STL
pipe.val().exportStl("MCTS.stl")