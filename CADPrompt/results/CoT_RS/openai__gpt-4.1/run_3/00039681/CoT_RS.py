import cadquery as cq

# Parameters
total_height = 0.56371
height1 = 0.242143  # First half height
height2 = 0.321568  # Second half height
outer_diameter = 1.0  # Example outer diameter, adjust as needed
hole_diam1 = 0.332143
hole_diam2 = 0.728571

# Step 1: Create the first half of the pipe (smaller hole)
pipe1 = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(hole_diam1 / 2)
    .extrude(height1)
)

# Step 2: Create the second half of the pipe (larger hole), starting at the top of the first
pipe2 = (
    pipe1
    .faces("<Z").workplane()
    .circle(outer_diameter / 2)
    .circle(hole_diam2 / 2)
    .extrude(height2)
)

# Export as STL
pipe2.val().exportStl("CoT_RS.stl")