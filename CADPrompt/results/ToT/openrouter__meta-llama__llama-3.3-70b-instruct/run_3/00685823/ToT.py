from cadquery import cq

# Define the square dimensions
length = 0.668421
width = 0.334211

diameter = 0.2625  # 70% of 0.375 units
height = 0.668421

# Create a new CADQuery assembly
result = cq.Workplane("XY").rect(length, width).extrude(-height)

# Create a circular cutout at the top-right corner
result = result.faces(">Z").workplane().moveTo(length - diameter, width - diameter).circle(diameter / 2).cutThruAll()

# Export the result to an STL file
result.val().exportStl("ToT.stl")