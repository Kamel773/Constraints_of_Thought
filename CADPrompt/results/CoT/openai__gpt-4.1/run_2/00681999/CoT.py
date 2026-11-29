import cadquery as cq

# Step 1: Create the base rectangle and extrude it to make a solid
rect_width = 0.75
rect_height = 0.5
thickness = 0.25  # Extrude thickness
base = cq.Workplane('XY').rect(rect_width, rect_height).extrude(thickness)

# Step 2: Define the cutout square
cutout_size = 0.25

# The Y center position of the square:
y_center_cutout = (rect_height / 2) - (cutout_size / 2)
x_center_cutout = 0

# Step 3: Cut the square from the rectangle
shape = (
    base
    .faces('>Z')  # Select the top face
    .workplane()
    .center(x_center_cutout, y_center_cutout)
    .rect(cutout_size, cutout_size)
    .cutBlind(-thickness)  # Cut through all
)

# Export the STL file
shape.val().exportStl("CoT.stl")
