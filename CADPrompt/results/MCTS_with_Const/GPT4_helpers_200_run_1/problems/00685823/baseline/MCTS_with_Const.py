import cadquery as cq
# Define parameters
length = 0.668421
width = 0.334211
height = 0.668421
diag = 0.2625 # cutout diameter
radius = diag / 2
# Create base rectangle
result = cq.Workplane("XY").rect(length, width).extrude(height)
# Position of the top-right corner (in XY plane)
x_corner = length / 2
y_corner = width / 2
# Make the circular cutout from the top-right corner on the top face (Z = height)
result = result.faces("+Z").workplane(origin=(0, 0, 0)).center(x_corner, y_corner).circle(radius).cutThruAll()
result.val().exportStl("MCTS_with_Const.stl")