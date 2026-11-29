import cadquery as cq

# Parameters
outer_diameter = 1.0  # Example outer diameter, adjust as needed
height1 = 0.242143     # Height of first section
height2 = 0.321568     # Height of second section
hole_diam1 = 0.332143  # First hole diameter
hole_diam2 = 0.728571  # Second hole diameter

# First section: smaller hole
pipe1 = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)
    .circle(hole_diam1/2)
    .extrude(height1)
)

# Second section: larger hole
pipe2 = (
    pipe1.faces(" >Z").workplane()
    .circle(outer_diameter/2)
    .circle(hole_diam2/2)
    .extrude(height2)
)

# Export the result as STL
pipe2.val().exportStl("CoT.stl")
