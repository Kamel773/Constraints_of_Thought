import cadquery as cq

# Dimensions
height1 = 0.242143  # First half height
height2 = 0.321568  # Second half height
total_height = 0.56371  # Total pipe height
hole_d1 = 0.332143  # Inner diameter for first half
hole_d2 = 0.728571  # Inner diameter for second half
outer_d = 1.0  # Outer diameter of the pipe (arbitrary, must be > hole_d2)

# First half: pipe with smaller hole
tube1 = (
    cq.Workplane("XY")
    .circle(outer_d / 2)
    .circle(hole_d1 / 2)
    .extrude(height1)
)

# Second half: pipe with larger hole, positioned at the top of the first half
tube2 = (
    cq.Workplane("XY")
    .workplane(offset=height1)
    .circle(outer_d / 2)
    .circle(hole_d2 / 2)
    .extrude(height2)
)

# Combine the two halves
pipe = tube1.union(tube2)

# Export as STL
pipe.val().exportStl("ToT.stl")