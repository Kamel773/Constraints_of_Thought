from cadquery import cq

# Step 1: Create a sketch of an irregular rhombus
points = [(-0.215997, -0.071707), (0.283196/2 - 0.086266, -0.571139/2 + 0.128415), (0.283196/2 + 0.154673, 0.571139/2 - 0.103869), (0.283196/3 - 0.094331, 0.571139 - 0.45031)]

# Step 2: Extrude the rhombus sketch to form the main body of the excavator
height = 0.493701
rhombus = (cq.Workplane("XY")
               .polyline(points)
               .close()
               .extrude(height))

# Step 3: Create a rectangular prism
width = 0.1323
length = 0.78659
prism_height = 0.203642
prism = (cq.Workplane("XY")
          .rect(width, length)
          .extrude(prism_height))

# Step 4: Rotate the rectangular prism around the Z-axis
rotation_angle = -41.7
prism = prism.rotate((0, 0, 1), (0, 0, 0), rotation_angle)

# Step 5: Translate the rectangular prism to the specified position
translation_vector = (0.223543, -0.361526, 0.301748)
prism = prism.translate(translation_vector)

# Step 6: Attach the rectangular prism to the center of one of the extruded edges on the rhombus
excavator = rhombus.union(prism)

# Export the model as an STL file
excavator.val().exportStl("Const.stl")