from cadquery import cq

cq = cq

# Define the points for the profile
p1= (0, 0)
p2 = (0.215,0.102138)
p3 = (0.338,0.059507)
p4 = (0.338+ 0.169,0.135891)
p5 = (0.338 + 0.169+ 0.169, 0.05773)
p6 = (0.676776, 0.08974)

# Create the profile
profile = cq.Workplane('XY').moveTo(p1[0], p1[1]).lineTo(p2[0], p2[1]).lineTo(p3[0], p3[1]).lineTo(p4[0], p4[1]).lineTo(p5[0], p5[1]).lineTo(p6[0], p6[1]).close()

# Extrude the profile to create the 3D object
obj = profile.extrude(0.75)

# Translate the object along the x-axis
obj = obj.translate((-.349931, 0, 0))

# Export the object as an STL file
obj.val().exportStl("ToT.stl")