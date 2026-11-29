import cadquery as cq

# Parameters
outer_diameter = 1.0  # You can adjust this as needed
height1 = 0.242143
height2 = 0.321568
hole_d1 = 0.332143
hole_d2 = 0.728571

# First half: smaller hole
pipe1 = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .circle(hole_d1/2)
    .extrude(height1)
)

# Second half: larger hole
pipe2 = (
    cq.Workplane("XY")
    .workplane(offset=height1)
    .circle(outer_diameter/2)
    .circle(hole_d2/2)
    .extrude(height2)
)

# Combine both sections
pipe = pipe1.union(pipe2)

# Export as STL
pipe.val().exportStl("ToT.stl")