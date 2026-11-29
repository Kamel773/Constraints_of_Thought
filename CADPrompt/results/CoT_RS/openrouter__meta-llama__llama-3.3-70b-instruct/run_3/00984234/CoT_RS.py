from cadquery import cq

# Create a sketch of a rectangle
rect = cq.Workplane("XY").rect(0.982759, 0.248276).extrude(0.827586)

# Cut out two small rectangles from the bottom left and bottom right corners
rect = rect.faces('>Z').rect(0.444828, 0.124138).cutThruAll()
rect = rect.faces('>Z').rect(0.444828, 0.124138).translate((0.982759 - 0.444828, 0)).cutThruAll()

# Adjust the final object's position by translating it to center it properly with respect to its width and adjust its height by 0.077586 units
obj = rect.translate((0, 0, 0.077586))

# Save the output as an STL file
obj.val().exportStl("CoT_RS.stl")