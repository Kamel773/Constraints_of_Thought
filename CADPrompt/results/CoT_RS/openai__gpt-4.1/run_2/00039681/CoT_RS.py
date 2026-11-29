import cadquery as cq

# Parameters
pipe_outer_diameter = 1.0  # example outer diameter, adjust as needed
height1 = 0.242143
height2 = 0.321568
hole_diam1 = 0.332143
hole_diam2 = 0.728571

# First half: smaller hole
pipe1 = (
    cq.Workplane('XY')
    .circle(pipe_outer_diameter / 2)
    .circle(hole_diam1 / 2)
    .extrude(height1)
)

# Second half: larger hole, continue from top face
pipe2 = (
    pipe1.faces('>Z')
    .workplane()
    .circle(pipe_outer_diameter / 2)
    .circle(hole_diam2 / 2)
    .extrude(height2)
)

# Export the result
pipe2.val().exportStl("CoT_RS.stl")