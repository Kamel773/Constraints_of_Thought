from cadquery import cq

# Define the dimensions
length = 0.668421
width = 0.334211
diameter = 0.2625
height = 0.668421

# Create a rectangular base plate
result = cq.Workplane("XY").rect(length, width).extrude(height)

# Create a circular cutout at the specified position and dimensions
circle_center = (width - diameter/2, length - diameter/2)
circle_radius = diameter/2
result = result.faces("+Z").workplane().moveTo(circle_center[0], circle_center[1]).circle(circle_radius).cutThruAll()

# Save the result to an STL file
result.val().exportStl("Const.stl")