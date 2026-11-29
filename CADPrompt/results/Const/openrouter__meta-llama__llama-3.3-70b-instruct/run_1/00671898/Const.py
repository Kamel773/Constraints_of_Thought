from cadquery import cq

total_length = 0.676776
peak1= 0.102138
trough1 = 0.059507
peak2= 0.135891
trough2 = 0.05773
peak3 = 0.089704
width = 0.20312

triangle1_base = total_length * (peak1- trough1) / (peak1 - trough1 + peak2 - trough2 + peak3)
triangle1_height = peak1

triangle2_base = total_length * (peak2- trough1) / (peak1 - trough1 + peak2 - trough2 + peak3)
triangle2_height = peak2

triangle3_base = total_length * (peak3- trough2) / (peak1 - trough1 + peak2 - trough2 + peak3)
triangle3_height = peak3

# Create the profiles of the three triangles
triangle1 = cq.Workplane("XY").moveTo(0, 0).lineTo(triangle1_base, 0).lineTo(triangle1_base / 2, triangle1_height).close()
triangle2 = cq.Workplane("XY").moveTo(triangle1_base, 0).lineTo(triangle1_base + triangle2_base, 0).lineTo(triangle1_base + triangle2_base / 2, triangle2_height).close()
triangle3 = cq.Workplane("XY").moveTo(triangle1_base + triangle2_base, 0).lineTo(triangle1_base + triangle2_base + triangle3_base, 0).lineTo(triangle1_base + triangle2_base + triangle3_base / 2, triangle3_height).close()

# Combine the profiles of the three triangles to form the 2D profile
profile = triangle1.union(triangle2).union(triangle3)

# Extrude the 2D profile by 0.75 units to form the 3D object
object = profile.extrude(0.75)

# Adjust the position of the object by translating it along the x-axis by -0.349931 units
final_object = object.translate((-0.349931, 0, 0))

# Export the final object as an STL file
final_object.val().exportStl("Const.stl")