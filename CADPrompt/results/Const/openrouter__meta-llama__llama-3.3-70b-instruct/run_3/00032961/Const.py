from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 1.49973
width = 0.16071
rect = cq.Workplane("XY").rect(length, width)

# Step 2: Add semi-circular ends to the rectangular base plate.
semicircle_diameter = length
circle_position1 = (0, width/2)
circle_position2 = (length, width/2)
semicircle1 = cq.Workplane("XY").moveTo(circle_position1[0], circle_position1[1]).circle(semicircle_diameter/2).extrude(width)
semicircle2 = cq.Workplane("XY").moveTo(circle_position2[0], circle_position2[1]).circle(semicircle_diameter/2).extrude(width)

# Step 3: Extrude the shape by a specified height to create the 3D object.
extrude_height = 0.05357
result = rect.extrude(extrude_height)

# Step 4: Create a hole with a specified diameter near the center of one semi-circular end.
hole_diameter = 0.080357
hole_position1 = (0.25*length, width/2)
result = result.faces("<Z").workplane().hole(hole_diameter/2)

# Step 5: Create another hole with the same diameter near the center of the other semi-circular end.
hole_position2 = (0.75*length, width/2)
result = result.faces("<Z").workplane().hole(hole_diameter/2)

# Save the result as an STL file
result.val().exportStl("Const.stl")