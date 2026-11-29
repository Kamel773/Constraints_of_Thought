from cadquery import cq

# Create a new CadQuery assembly
# assembly = cq.Assembly()  # This line is not necessary in this context

# Define the parameters
height_large_cylinder = 0.75
radius_large_cylinder = 0.2351695
height_small_cylinder = height_large_cylinder / 8
radius_small_cylinder = radius_large_cylinder / 4
height_third_cylinder = height_small_cylinder * 2
radius_third_cylinder = radius_small_cylinder / 2
padding = 0.247881

diameter_large_cylinder = 0.470339
diameter_small_cylinder = diameter_large_cylinder / 4
diameter_third_cylinder = diameter_small_cylinder / 2

# Create the large cylinder
large_cylinder = cq.Workplane("XY").circle(diameter_large_cylinder/2).extrude(height_large_cylinder)

# Create the small cylinder
small_cylinder = (cq.Workplane("XY")
                 .center(diameter_large_cylinder/2- padding, 0)
                 .circle(diameter_small_cylinder/2)
                 .extrude(height_small_cylinder))

# Create the third cylinder
third_cylinder = (cq.Workplane("XY")
                 .center(diameter_large_cylinder/2- padding, 0)
                 .circle(diameter_third_cylinder/2)
                 .extrude(height_third_cylinder))

# Combine the cylinders into a single assembly
result = large_cylinder.union(small_cylinder).union(third_cylinder)

# Rotate the assembly by -90 degrees around the Y-axis
result = result.rotate((0,1,0), (0,0,0), -90)

# Save the result as an STL file
result.val().exportStl("CoT.stl")