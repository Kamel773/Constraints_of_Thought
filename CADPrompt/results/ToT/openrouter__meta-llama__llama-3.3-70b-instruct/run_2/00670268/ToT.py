from cadquery import cq

cq = cq
# Create the large cylinder
result = (cq.Workplane("XY")
           .circle(0.2351695)
           .extrude(0.75)
           )

# Create the second cylinder
second_cylinder = (cq.Workplane("XY")
                  .circle(0.076271)
                  .extrude(0.082627)
                  )

# Position the second cylinder
result = result.union(second_cylinder.translate([0, -0.247881, 0.3675]))

# Create the third cylinder
third_cylinder = (cq.Workplane("XY")
                 .circle(0.0379905)
                 .extrude(0.190678)
                 )

# Position the third cylinder
result = result.union(third_cylinder.translate([0, -0.247881, 0.3675]))

# Rotate the entire assembly
result = result.rotate((0, 1, 0), (0, 0, 0), -90)

# Export the result as STL
result.val().exportStl("ToT.stl")