from cadquery import cq

# Step 1: Create a rectangular base plate with specific dimensions.
base = cq.Workplane("XY").rect(0.440093, 0.143395).extrude(0.143395)

# Step 2: Extrude the base rectangle to form the base of the box.
base = base.faces("<Z").workplane().rect(0.440093, 0.143395).extrude(0.143395)

# Step 3: Sketch the outer walls of the box on the top surface of the base.
outer_walls = base.faces("<Z").workplane().rect(0.440093, 0.143395)

# Step 4: Sketch the inner walls of the box inside the outer walls.
inner_walls = outer_walls.rect(0.382387, 0.143395)

# Step 5: Fillet the inner walls to smooth the corners.
inner_walls = inner_walls.fillet(0.017381)

# Step 6: Extrude the wall sketch upwards to create the walls of the open box.
walls = inner_walls.extrude(0.131228)

# Step 7: Adjust the final position of the box by translating it to the center.
box = walls.translate((0.5 * 0.440093 -0.030417, 0.5 * 0.143395 - 0.030417 +0.001564, 0.5 * 0.143395))

# Export the solid object as an STL file.
box.val().exportStl("Const.stl")