from cadquery import cq

diameter_large_cylinder = 0.059646
height_large_cylinder = 0.750036

diameter_small_cylinder = diameter_large_cylinder / 2
length_small_cylinder = 5 * height_large_cylinder

# Create the large cylinder
large_cylinder = cq.Workplane("XY").circle(diameter_large_cylinder/2).extrude(height_large_cylinder)

# Create the small cylinder
small_cylinder = (cq.Workplane("XY")
                     .circle(diameter_small_cylinder/2)
                     .extrude(length_small_cylinder)
                     .translate((0, 0, -length_small_cylinder + height_large_cylinder)))

# Combine the large and small cylinders into a single object
final_object = large_cylinder.union(small_cylinder)

# Save the final object as an STL file
final_object.val().exportStl("Const.stl")