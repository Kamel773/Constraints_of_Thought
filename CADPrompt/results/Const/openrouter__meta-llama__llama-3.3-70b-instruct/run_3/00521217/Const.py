from cadquery import cq

diameter_large_cylinder = 0.059646
height_large_cylinder = 0.750036
diameter_small_cylinder = diameter_large_cylinder / 2
height_small_cylinder = 5 * height_large_cylinder

# Create a large cylinder with specified dimensions
large_cylinder = cq.Workplane("XY").circle(diameter_large_cylinder/2).extrude(height_large_cylinder)

# Extrude the large cylinder
extruded_large_cylinder = large_cylinder

# Create the smaller cylinder with calculated dimensions
small_cylinder = (cq.Workplane("XY")
                 .circle(diameter_small_cylinder/2)
                 .extrude(height_small_cylinder)
                 .translate((0, 0, -height_large_cylinder)))

# Combine the large and small cylinders into a single object
final_object = extruded_large_cylinder.union(small_cylinder)

# Save the final object as an STL file
final_object.val().exportStl("Const.stl")