from cadquery import cq

# Define the square dimensions
length = 0.668421
width = 0.334211

diameter = 0.2625  # 70% of 0.375 units
radius = diameter / 2

# Create a new CADQuery assembly
result = cq.Workplane("XY").rect(length, width).extrude(-0.668421)

# Create a circular cutout at the top-right corner
result = result.faces("<Z").workplane().moveTo(length - radius, width - radius).circle(radius).cutThruAll()

# Save the result as an STL file
result.val().exportStl("ToT.stl")