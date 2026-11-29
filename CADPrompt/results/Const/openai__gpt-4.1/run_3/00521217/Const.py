import cadquery as cq

# Step 1: Define main cylinder dimensions
main_cyl_diam = 0.059646
main_cyl_height = 0.750036

# Step 3: Define small cylinder dimensions (half diameter, 5x height)
small_cyl_diam = main_cyl_diam / 2
small_cyl_height = main_cyl_height * 5

# Step 1 & 2: Create the main cylinder at the origin, base on XY plane
main_cylinder = (
    cq.Workplane('XY')
    .circle(main_cyl_diam / 2)
    .extrude(main_cyl_height)
)

# Step 3 & 4: Create the small cylinder, aligned and attached under the main cylinder
# Its top face must be flush with the base of the main cylinder at z=0, so it must be translated -small_cyl_height in Z
small_cylinder = (
    cq.Workplane('XY')
    .circle(small_cyl_diam / 2)
    .extrude(small_cyl_height)
    .translate((0, 0, -small_cyl_height))
)

# Step 5: Union the two cylinders
result = main_cylinder.union(small_cylinder)

# Export the result as STL
result.val().exportStl("Const.stl")