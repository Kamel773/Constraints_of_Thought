from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
base = cq.Workplane("XY").rect(0.440093, 0.143395).extrude(0.143395)

# Step 2: Extrude the rectangular base to form the base of the box.
base = base.faces("+Z").workplane().rect(0.440093, 0.143395).extrude(-0.143395)

# Step 3: Sketch the outer and inner rectangles for the walls on the top surface of the base.
outer_rect = base.faces("+Z").workplane().rect(0.440093, 0.143395)
inner_rect = outer_rect.faces("+Z").workplane().rect(0.382387, 0.08598)

# Step 4: Extrude the sketch upwards to create the walls of the open box.
walls = outer_rect.extrude(0.131228)

# Step 5: Add a small rounded edge or chamfer to the inside corners of the wall.
chamfer_radius = 0.017381
walls = walls.edges("<(Z<=0.131228)").fillet(chamfer_radius)

# Step 6: Adjust the final position of the box by translating it to the center.
length = 0.440093
width = 0.143395
height = 0.143395 + 0.131228
x = length/2 - 0.030417
y = width/2 - 0.030417 + 0.001564
z = height/2
box = walls.translate((x, y, z))

# Save the output as an STL file
box.val().exportStl("Const.stl")