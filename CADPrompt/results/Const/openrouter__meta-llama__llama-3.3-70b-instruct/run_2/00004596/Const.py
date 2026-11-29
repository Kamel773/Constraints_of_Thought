from cadquery import cq

# Define the outer cylinder dimensions and orientation.
outer_diameter = 0.75
height = 1.5
orientation = "horizontal"

# Define the inner hole dimensions and alignment.
inner_diameter = 0.3125

# Create the outer cylinder.
outer_cylinder = (cq.Workplane("XY")
                    .circle(outer_diameter / 2)
                    .extrude(height))

# Create the inner cylinder.
inner_cylinder = (cq.Workplane("XY")
                    .circle(inner_diameter / 2)
                    .extrude(height))

# Create the hollow cylinder by subtracting the inner hole from the outer cylinder.
hollow_cylinder = outer_cylinder.cut(inner_cylinder)

# Orient the hollow cylinder horizontally as required.
hollow_cylinder = hollow_cylinder.rotate((0, 0, 0), (1, 0, 0), 90)

# Save the hollow cylinder as an STL file.
hollow_cylinder.val().exportStl("Const.stl")