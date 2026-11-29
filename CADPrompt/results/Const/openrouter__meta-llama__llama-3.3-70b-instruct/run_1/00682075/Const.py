from cadquery import cq

# Create a base level rectangle for the pedestal profile
base = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25)

# Draw a second rectangle on top of the base for the second step
second_step = cq.Workplane("XY").rect(0.75 - 0.25, 0.5).translate((0, 0.5)).extrude(0.25)

# Add a third rectangle on top for the third step
third_step = cq.Workplane("XY").rect(0.75 - 0.25*2, 0.5).translate((0, 0.5 + 0.5)).extrude(0.25)

# Connect the rectangles to form a closed shape
profile = base.union(second_step).union(third_step)

# Translate the pedestal to the specified final position
pedestal = profile.translate((0.375,0.25, -0.020659))

# Save the output as an STL file
pedestal.val().exportStl("Const.stl")