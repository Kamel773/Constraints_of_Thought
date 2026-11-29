from cadquery import cq

# Step 1: Create a sketch of a long rectangle for the wrench body
length = 0.848067
width =0.197368

# Step 2: Replace the ends of the rectangle with two circles
radius1 = 0.157782/ 2
radius2 = 0.196626 / 2

# Step 3: Ensure each circle has a larger diameter than the width of the rectangle
if radius1*2<= width:
    radius1 = width / 2 +0.01 # add a small margin to the radius
if radius2*2<= width:
    radius2 = width / 2 +0.01 # add a small margin to the radius

assert radius1 *2> width, "The diameter of the first circle is not larger than the width of the rectangle"
assert radius2 *2> width, "The diameter of the second circle is not larger than the width of the rectangle"

# Step 4: Extrude the sketch to form the basic shape of the wrench
extrude_height = 0.1  # assuming an extrude height of 0.1 units

# Step 5: Create two circular holes within the two circular ends of the wrench
hole_radius = 0.094737 / 2

# Create the CAD model
result = (cq.Workplane("XY")
           .moveTo(0, width/2)
           .lineTo(length, width/2)
           .lineTo(length, -width/2)
           .lineTo(0, -width/2)
           .close()
           .fillet(0.01)  # add a small fillet to avoid sharp edges
           .extrude(extrude_height)
           .faces("<Z")  # select the bottom face
           .hole(hole_radius)
           .faces(">Z")  # select the top face
           .hole(hole_radius)
           )

# Save the model as an STL file
result.val().exportStl("Const.stl")