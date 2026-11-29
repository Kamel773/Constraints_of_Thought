import cadquery as cq

# Parameters
total_height = 0.56371
first_half_height = 0.242143
second_half_height = 0.321568
hole_diam_1 = 0.332143
hole_diam_2 = 0.728571
outer_diam = 1.0  # Assume an outer diameter larger than both holes

# Create first half of the pipe
pipe = (
    cq.Workplane("XY")
    .circle(outer_diam / 2)
    .circle(hole_diam_1 / 2)
    .extrude(first_half_height)
)

# Create second half with larger hole diameter
pipe = (
    pipe.faces(" >Z")
    .workplane()
    .circle(outer_diam / 2)
    .circle(hole_diam_2 / 2)
    .extrude(second_half_height)
)

# Export to STL
pipe.val().exportStl("CoT.stl")